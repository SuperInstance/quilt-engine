# Conformance: quilt-engine against beam-quilt SPEC.md

Checked by reading the code against
[SPEC.md v1.2](https://github.com/SuperInstance/beam-quilt/blob/main/SPEC.md),
December 2026. Status means:

- **yes**: the library does it, and a test holds it there
- **untested**: the code does it, no test checks it directly
- **partial**: some of the clause; the gap is named
- **not yet**: nothing in the code does it

Paths are under `quilt_engine/` unless they start with `examples/`; tests
are under `tests/`.

## 1. Patch

| Requirement | Status | Implemented in | Tested in | What is missing |
|---|---|---|---|---|
| P1 fixed, human-readable description: name, accepts, emits (typed), cost | partial | `patches/manifest.py` `PatchManifest`, one example JSON | `test_envelope.py` `TestManifest`; `test_versioning.py` (manifest cites the derived version) | Nothing at a seam reads the manifest; accepts and emits are not enforced |
| P2 every output carries WHY and COST | partial | `core/contract.py` `ContractResult`, `AlgorithmContract.run` | `test_envelope.py` `TestContractShape` | The seam judges and decisions do not go through the contract callable, so a decision carries no why or cost |
| P3 useful or honestly evaluable alone | not yet | no real patch: `examples/edge_fleet_node.py` is a stub | none | A patch to judge |
| P4 own log of dated readings; acting accounts for their date | partial | `core/state.py` `Reading`, `StateStore`; `seams/jev.py` pool expiry and projection horizon | `test_pair.py`, `test_projection.py` | A trendless or refused-projection course reading is used however old it is |
| P4 never read or write another patch's log | partial | separate books; the two-process demo shares only files of envelopes | `test_demo.py` | By convention only. `seams/pair.py` `JevPair` holds both books in one process |
| P5 both sides book every crossing, under the governing contract; only agreed entries are shared | partial | `core/state.py` `agreed_crossings`; `core/payload.py`; `core/versioning.py` | `test_pair.py`, `test_payload.py`, `test_versioning.py` | `agreed_crossings` compares id, payload hash and contract version. It does not compare contract names: two unversioned books naming different contracts count as agreed |
| P5 ledger of transmissions and decisions, garbage-collected at the declared rate | partial | `StateStore.gc` (readings only) | `test_pair.py` `TestGc` | Nothing reads `log_gc_rate` or calls `gc`; decisions go to the seam log, not the ledger |
| P6 haltable; the station survives the patch's absence | partial | plain processes | `test_demo.py` (kill either side, SIGTERM) | No notion of a station; `engine/` is empty |

## 2. Transmission

| Requirement | Status | Implemented in | Tested in | What is missing |
|---|---|---|---|---|
| T1 payload type declared | untested | `core/envelope.py` refuses an empty type | none direct | Untypable crossings are not decomposed: `distill/` is empty |
| T2 exactly one ending | yes | `core/envelope.py` `Ending` | `test_envelope.py` | The four endings are labels; no code moves or mutates anything differently |
| T2 the choice is logged | yes | ledger entries and seam log carry `ending` | `test_pair.py` `TestSeamLogC2` | |
| T2 COPY never default, attributable | partial | `copy_authorized_by` required on the envelope | `test_envelope.py` `TestCopyIsNeverADefault` | The attribution travels on the envelope but is not written to either book or the seam log |
| T3 sender judge profiles before crossing | partial | `seams/pair.py` `JevPair.cross`; `seams/jev.py` `SenderJev` | `test_pair.py` | An envelope with no profile is accepted; payload offers, receipts and replies cross unprofiled |

## 3. The seam handshake

| Requirement | Status | Implemented in | Tested in | What is missing |
|---|---|---|---|---|
| 1 sender profile is a typed vector and does not decide | yes | `SenderJev.project` | `test_pair.py` | The judge is a small deterministic stand-in |
| 2 only payload and profile cross, no state references | partial | the envelope is plain JSON | `test_envelope.py`, `test_demo.py` | The envelope also carries type, ending, budget, provenance and contract citation; nothing inspects a payload for references |
| 3 receiver re-measures and picks comparatively against the pool | yes | `ReceiverJev.measure`, `evaluate` | `test_receiver.py` `TestComparativePick` | Admissibility and viability floors are fixed numbers applied to the pick |
| 3 deadband (band, yaw-time): Hold, HoldWatch, Act; timer resets inside the band | yes | `Deadband`, `ReceiverJev.evaluate` | `test_receiver.py` `TestDeadbandTiming` | |
| 3 band stays inside the safety corridor | yes | `Deadband.__post_init__` | `test_receiver.py` `TestDeadbandShape` | Only when a corridor is supplied |
| 3 responses: accept-best, clarify/narrow, refuse (logged, profile returned) | yes | `ReceiverJev._policy`, `JevPair.cross` | `test_receiver.py`, `test_pair.py` `TestRefusalReturn` | |
| 3 response: escalate | not yet | the `Escalate` type exists | none | The policy never returns it |
| 3 parameters, context, excursion start and duration, outcome in the seam log (MUST) | not yet | the log has the outcome, expected course and projection | `test_projection.py` `TestSeamLogAudit` (those only) | Band, yaw-time, context, excursion start and duration are not logged |
| 3 conformal calibration of band edges; learned parameters | not yet | parameters are constructor arguments | none | Design note: [DESIGN-V04](../DESIGN-V04-fog-prediction.md) |
| 4 divergence recorded verbatim, never averaged | yes | `ReceiverJev._check_disagreement` | `test_receiver.py` `TestDisagreement`, `test_pair.py` | Compares completeness, substance and aspects, not merit |
| 5 an acting B profiles the transformed result as the next sender | not yet | `engine/` is empty | none | |

## 4. Gates and graduation

| Requirement | Status | Implemented in | Tested in | What is missing |
|---|---|---|---|---|
| G1 gates judge the instance | partial | every candidate is measured; every payload's hash and size are checked | `test_receiver.py`, `test_payload.py` | No gate abstraction; the demo's standing settle orders are by contract type |
| G2 graduate formula-shaped gates to equations | not yet | none | none | |
| G3 keep a judge on spot-check duty | not yet | none | none | |

## 5. Consent and visibility

| Requirement | Status | Implemented in | Tested in | What is missing |
|---|---|---|---|---|
| C1 enrolment and departure by the owner; COPY does not outlive them | not yet | none | none | No owner, enrolment or departure in the code |
| C2 every crossing logged with type, profile, pick, ending, cost; readable by the owner | partial | `JevPair` seam log; JSONL books | `test_pair.py` `TestSeamLogC2` | In the demo, payload, revision and reply crossings reach the books but not a seam-log line with all five fields; no reader tool |
| C3 halt any patch, and the whole quilt, without its cooperation | partial | operating-system signals | `test_demo.py` `TestExternalHalt` | No whole-quilt halt |

## Built beyond the SPEC

Payload offer, settle and dispute (`core/payload.py`,
[V02-REPORT](../V02-REPORT.md)); contract versioning
(`core/versioning.py`, [DESIGN-V03](../DESIGN-V03-contract-versioning.md),
[FIX-REPORT](../FIX-REPORT.md)); reading trends and projection
(`core/state.py`). The SPEC does not require these and this table does not
grade them.
