# Degen-1 engineering completion and self-audit

Checkpoint: 2026-12-03. Scope: civilian 1U Earth-imaging spacecraft and
ground-to-print chain. Goal: get as close as public evidence and reproducible
design work allow to [D1-DES-STD-001](Theoretical_Buildability_Standard.md).
This is a working branch, not a release. Do not merge into main. Do not
purchase, operate RF or hardware, file, or contact third parties in this pass.

## Configuration and claims

- Branch started from `c71f1eb0b3a234c2f0fb9ddcabb7293bf9181bc0`.
- The [detailed-design completeness register](../Components/design_baseline/COMPLETENESS_MATRIX.md)
  describes the current BIRDS-derived design; the earlier mixed-vendor
  [closure register](../Components/phase1_closure/README.md) is historical
  evidence, not the current architecture's BOM. Neither closes G1.
- Compile specifications and offline tests even where a physical interface is
  blocked. Do not use speculative integrated CAD, flight performance or
  simulation outputs to close component evidence or later release gates.
- Preserve original vendor URL, identity, revision, tested conditions and
  local-only/redistribution status. Confidence is scoped to the exact claim.
  Never substitute family or demo-board behavior for an exact part guarantee.

## Exit-criteria ledger

| D1-DES-STD-001 | Starting disposition | Next reproducible deliverable |
| --- | --- | --- |
| 1. Fixed mission and complete functional part coverage | Mission fixed; current component completeness open | Reconcile historical register to current design by function without importing obsolete part selections |
| 2. Exact COTS configuration and evidence | Candidate selections, incomplete properties | Start with radio-rail evidence ledger; then camera current/connector, EPS and battery limits and independent closure work |
| 3. Custom release packages | Partial interfaces/topologies, not released | Package per-assembly specifications, schematic/drawing, constituent BOM, manufacturing assumptions and measurable acceptance tests |
| 4. Integrated interfaces | Radio logical map checked, pin/timing/mechanical and fault interfaces open | Reconcile electrical nets and power states across OBC/EPS/harness/carrier, then mechanical and RF interfaces |
| 5. Traceable budgets | Scalar and hypothetical models available, no current integrated claim | Build input provenance tables, bounds and reproducible separate engineering screens before integrated rollup |
| 6. Fit to 1U/deployer reference | Preliminary geometry and open interferences | Use verified upstream structure geometry and actual tolerances; resolve or explicitly list interference blockers |
| 7. Flight and ground software | Design concepts; no released end-to-end chain | Implement hardware-independent image framing/reassembly, integrity checks and safe-state harness first; do not invent unresolved camera or correct radio register interfaces |
| 8. Build and verification plan | Preliminary integration plan | Specify inspection, assembly order and measurable verification criteria, distinguish executed software tests from future hardware tests |
| 9. Downstream dependencies | Tracked and uncompleted | Reconcile dated public provisional constraints and retain mission-specific approvals, quote/ICD, tests and independent review as downstream |
| 10. Reviewer traceability | Partial; earlier readiness checklist not a current proof | Maintain claim-to-source, calculation, interface and acceptance-check links, then audit each criterion from a fresh checkout |

## First verified checkpoint: archive custody

On the starting public checkout, the detailed verifier rejected 18 checked-in
text sources; each mismatch reproduced the archived size **and SHA-256** by
changing LF to CRLF, without editing the manifest. Git attributes now restore
those 18 exact byte streams on clean checkout. Detailed verification confirms
25 hashes and 36 absent local-only records. The historical verifier now
distinguishes record consistency (52 records, no errors in a public checkout)
from the 27 local-only archive files it cannot inspect. Strict mode in both
scripts rejects missing files; an intentional alteration of a tracked archive
failed its SHA-256 check. Reports are unchanged unless explicitly requested.
No component performance or flight acceptance follows from these checks.

The existing radio pinmap/isolation, harness and inhibit checks passed at the
starting commit. The scalar and thermal scripts ran; regeneration changed
CSV line endings and at least two last-digit floating-point values under
Python 3.12.16. No analytical model result changed classification, and
regenerated CSVs were not committed. Preserve TMI-001's limitations.

## Resume here

1. Extend radio switched-domain inventory beyond the resistor calculation:
   account for C2/C4, switch recommended/load capacitance, the module,
   translator pins, cross-rail paths and board uncertainty by exact source.
   A partial known total is not an upper bound; leave decay time and G1 open
   if the complete envelopes cannot be supported. Separate public gaps from
   later characterized inputs and choose a documented alternate if warranted.
2. Reconcile exact camera and battery evidence and begin offline image
   transport and safe-state tests when hardware-independent. Architecture
   work must not silently redefine the mission, operational spectrum,
   launch/deployer, or application-layer security.
3. Work through the remaining ledger and update this file with verified
   artifacts, operating assumptions, changed status and next tractable step.
   When no independent work remains, audit against all ten criteria and report
   each as met, partially met or blocked with evidence and next owner action.

### 2026-12-03: radio switched-domain evidence checkpoint

[Rail inventory](../Components/design_baseline/D1-COM-001_switched_domain.md)
ties the existing rail parts to exact current sources and identifies a newly
documented quick-discharge switch variant for trade, not substitution. Complete
capacitance/injection envelopes, current-limited startup and circuit release
remain open. Move to additional Phase 1 camera/battery evidence and reversible
offline image-transport work rather than repeating the same radio source sweep
without new evidence. Keep the radio hardware package open in the ledger.
