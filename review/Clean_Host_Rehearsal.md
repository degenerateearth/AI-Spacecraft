# EC-037 — Clean-host desk demo installation (2026-12-25 Central)

**Scope:** no-hardware synthetic image fixture. This addresses a gap in the
first-reader walkthrough: previous tests used a host with Pillow already
installed and the quick-start named no version. It does not change the
desk assembly or prove phone capture, paper printing, integrated hardware,
radio, flight, or The Print Test.

## Reproduce a known synthetic-only result

The current engineering branch includes
[requirements-rehearsal-py312.txt](../software/offline/requirements-rehearsal-py312.txt).
Use it to reproduce the recorded fixture, not as a universal production
dependency recommendation. Read the [security note](#security-and-platform-limits)
below first. You need CPython 3.12 with venv/pip and an internet connection
for the initial download. Existing computer only; no paid software or
new equipment. [Official Python downloads](https://www.python.org/downloads/).
Check architecture/version before installing. The selected prebuilt wheels
are approximately 4.9–7.3 MB each; Python installation and free disk space
are separate. Do not install a global library or use admin privileges.

From a fresh current branch checkout, in Windows PowerShell
(64-bit x86 CPython 3.12; use new folder names if they exist):

```powershell
py -3.12 --version
py -3.12 -m venv .venv-rehearsal
.\.venv-rehearsal\Scripts\python.exe -m pip --isolated download --index-url https://pypi.org/simple --only-binary=:all: --require-hashes --no-deps -r software/offline/requirements-rehearsal-py312.txt -d wheel-cache
.\.venv-rehearsal\Scripts\python.exe -m pip --isolated install --no-index --find-links wheel-cache --only-binary=:all: --require-hashes --no-deps -r software/offline/requirements-rehearsal-py312.txt
.\.venv-rehearsal\Scripts\python.exe -m pip check
.\.venv-rehearsal\Scripts\python.exe -m unittest discover -s software/offline -v
.\.venv-rehearsal\Scripts\python.exe software/offline/demo.py demo-clean
```

macOS/Linux shell (CPython 3.12 installed as python3.12 or equivalent):

```sh
python3.12 --version
python3.12 -m venv .venv-rehearsal
.venv-rehearsal/bin/python -m pip --isolated download --index-url https://pypi.org/simple --only-binary=:all: --require-hashes --no-deps -r software/offline/requirements-rehearsal-py312.txt -d wheel-cache
.venv-rehearsal/bin/python -m pip --isolated install --no-index --find-links wheel-cache --only-binary=:all: --require-hashes --no-deps -r software/offline/requirements-rehearsal-py312.txt
.venv-rehearsal/bin/python -m pip check
.venv-rehearsal/bin/python -m unittest discover -s software/offline -v
.venv-rehearsal/bin/python software/offline/demo.py demo-clean
```

These are separate per-OS recipes, not an instruction to run both.
No activation script or policy change is required. Stop at an error
rather than retrying with disabled hashes or source compilation. If
the lock cannot resolve the platform, record the architecture, Python
version and error. Do not assume older Intel macOS releases or Windows
ARM64 are supported by these specific wheels.

Open `demo-clean/print.html` locally, and compare the SHA-256 in
`manifest.json` with the archived JPEG. The recorded Linux demo recovered
segment 10/19, wrote 9,503 bytes and had SHA-256
`63d25d63822f1c985c039ba51d91f483776442ff202cef0bb21b2abebb414446`.
Verify the manifest against **your** generated files; JPEG codec builds
can produce different bytes. Record discrepancy rather than silently
claiming exact reproduction. The complete suite reports 20 tests,
no skips, on the tested environment. Do not claim an actual Earth
photo or paper print.

For the frozen Rev A kit, verify its unchanged archive and extracted
manifest first; this new requirements file is intentionally **not**
inside that historic release. Use the current branch's lock file with
the extracted kit only for the same synthetic-only rehearsal.

## Exact wheel evidence

All four files were retrieved from the official PyPI package index
on December 25, and compared with the release metadata's SHA-256.
The local downloads are not redistributed in this repository.

| Platform (CPython 3.12) | Bytes | SHA-256 | Evidence |
|---|---:|---|---|
| Linux x86_64 manylinux 2.27/2.28 | 7,144,542 | `42d63be3af4f9b951b199b0a9d23365d37ab14687e6d77b74940432c8515c4ca` | Download, install, tests and demo |
| Windows AMD64 | 7,272,166 | `ff3fe9eb621fbb9db4c4be33ab946f6bac5f98ab50ca8d3260503653656c961b` | Download only |
| macOS Intel, wheel tag 10.13+ | 5,568,643 | `67c8d44ad89fa7eb88de5d6ef6199b1e03dd24974f85a67639fc8badb801fe79` | Download only |
| macOS ARM64, wheel tag 11.0+ | 4,852,329 | `fc481f742ccda20e9ed760b8f978dff50f2a4e9bc253ac167fb0a05b0783ef52` | Download only |

Wheel tags are not a full OS/CPU compatibility guarantee. Linux
3.12.16/pip 26.3/Pillow 13.0.0 was installed into a new venv using
`--no-index` and the verified wheel directory. `pip check` clean,
20 tests ran without skips, synthetic JPEG matched the previous
digest, print HTML SHA-256
`c1858cb36d31552c344cd9c2661cc70ded3fd2e05b3aa30875ebbc7a73090ff8`.
Tampering with a separate copy of the Linux wheel produced pip hash
refusal (exit 1); the intact install still reported 13.0.0.
Fresh extraction of the unchanged Rev A kit passed all 50 manifest
file checks and 20 tests under the new venv. No Windows or macOS
installation/execution or actual off-network host security test was
performed; cross-platform wheel retrieval is not platform execution.

## Security and platform limits

The [maintainer's December 21 advisory](https://github.com/python-pillow/Pillow/security/advisories/GHSA-rr9w-vmjp-9cg9)
lists Pillow <=13.0.0 affected by a low-severity ImageMath arithmetic
crash and names 13.1.0 as patched. On December 25 the PyPI 13.1.0
release endpoint returned 404; no patched release was available
by that route. The desk scripts do not import or use ImageMath.
Do not treat a hash as protection from vulnerabilities. This lock
documents the known synthetic-only historical environment; it is
not approval to process arbitrary untrusted images. For later actual
photo work, use only your own trusted JPEG/PNG and a currently
supported, reviewed Pillow version; check advisories and run the
full regression suite before changing the recorded environment.
No exploit test was run.

Sources: [release](https://pypi.org/project/pillow/13.0.0/),
[release metadata](https://pypi.org/pypi/pillow/13.0.0/json),
[pip hash-checking mode](https://pip.pypa.io/en/stable/topics/secure-installs/),
[Pillow installation](https://pillow.readthedocs.io/en/stable/installation/basic-installation.html),
[security guidance](https://pillow.readthedocs.io/en/stable/handbook/security.html).
Metadata response SHA-256
`e6483bc523d9733e48f8f93fac998afa1db6feab6c3ed63d04bf595d11fed7fe`.
