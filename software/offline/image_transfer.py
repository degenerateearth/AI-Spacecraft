"""Transport-independent, single-image offline transfer reference."""
from dataclasses import dataclass
from hashlib import sha256
import struct
import zlib

MAX_IMAGE = 100_000
MAX_SEGMENTS = 4096


class TransferError(ValueError):
    """Record or transfer does not satisfy the local reference profile."""


@dataclass(frozen=True)
class Manifest:
    image_id: int
    size: int
    chunk_size: int
    digest: bytes

    def __post_init__(self):
        if type(self.image_id) is not int or not 0 <= self.image_id < 2**64:
            raise TransferError("invalid image ID")
        if (type(self.size) is not int or not 1 <= self.size <= MAX_IMAGE
                or type(self.chunk_size) is not int or not 1 <= self.chunk_size <= self.size
                or self.count > MAX_SEGMENTS):
            raise TransferError("image size or segmentation outside local limits")
        if type(self.digest) is not bytes or len(self.digest) != 32:
            raise TransferError("expected a 32-byte SHA-256 digest")

    @property
    def count(self):
        return (self.size + self.chunk_size - 1) // self.chunk_size

    def size_at(self, index):
        if type(index) is not int or not 0 <= index < self.count:
            raise TransferError("segment index outside manifest")
        return min(self.chunk_size, self.size - index * self.chunk_size)


def segment_crc(image_id, index, total, payload):
    """CRC-32 over canonical local metadata and payload; not wire framing."""
    return zlib.crc32(struct.pack(">QHH", image_id, index, total) + payload)


@dataclass(frozen=True)
class Segment:
    image_id: int
    index: int
    total: int
    payload: bytes
    crc: int


class Sender:
    def __init__(self, image_id, payload, chunk_size):
        if type(payload) is not bytes or not 1 <= len(payload) <= MAX_IMAGE:
            raise TransferError("expected a bounded, nonempty immutable source")
        self._payload = payload
        self._manifest = Manifest(image_id, len(payload), chunk_size, sha256(payload).digest())

    @property
    def manifest(self):
        return self._manifest

    def segment(self, index):
        m = self.manifest
        size = m.size_at(index)
        start = index * m.chunk_size
        data = self._payload[start:start + size]
        return Segment(m.image_id, index, m.count, data, segment_crc(m.image_id, index, m.count, data))


class Receiver:
    def __init__(self, manifest):
        if not isinstance(manifest, Manifest):
            raise TransferError("manifest required")
        self._manifest = manifest
        self._parts = {}

    @property
    def manifest(self):
        return self._manifest

    def accept(self, segment):
        """Return True for new data, False for an identical repeat."""
        m = self.manifest
        if not isinstance(segment, Segment):
            raise TransferError("segment required")
        if (type(segment.image_id) is not int or segment.image_id != m.image_id
                or type(segment.total) is not int or segment.total != m.count):
            raise TransferError("segment does not match current transfer")
        if type(segment.payload) is not bytes or len(segment.payload) != m.size_at(segment.index):
            raise TransferError("wrong segment payload length")
        if (type(segment.crc) is not int
                or segment.crc != segment_crc(m.image_id, segment.index, m.count, segment.payload)):
            raise TransferError("segment CRC mismatch")
        if segment.index in self._parts:
            if self._parts[segment.index] != segment.payload:
                raise TransferError("conflicting duplicate")
            return False
        self._parts[segment.index] = segment.payload
        return True

    def missing(self):
        return tuple(i for i in range(self.manifest.count) if i not in self._parts)

    def finish(self):
        """Return bytes only if complete and equal to the expected digest."""
        m = self.manifest
        if len(self._parts) != m.count:
            raise TransferError("transfer incomplete")
        result = b"".join(self._parts[i] for i in range(m.count))
        if sha256(result).digest() != m.digest:
            raise TransferError("whole-image SHA-256 mismatch; restart transfer")
        return result
