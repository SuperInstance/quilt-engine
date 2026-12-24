# quilt-engine

**A Python library implementing beam-quilt's transmission envelope and Jev-pair seam arbitration: two processes, no shared memory, proposals evaluated comparatively with a deadband.**

For builders of sovereign edge and fleet nodes — devices that must coordinate with peers without a central command, on hardware the owner already has, where every influence one node exerts on another is a logged, refusable proposal.

## Run it

Python 3.11 or newer, standard library only. From the repository root:

```sh
python3 -m unittest discover -s tests
python3 examples/two_process_demo.py --dir "$(mktemp -d)"
```

The demo starts two processes that share nothing but files, and checks its own books: hold, watch, act, refuse, a disagreement, a payload tampered in transit, and a contract revised mid-run. It waits on real clocks, so give it half a minute or so.

## Status

**v0 built (2026-10-21); v0.1 same day.** The BUILD-BRIEF deliverables are implemented and acceptance-tested: `TransmissionEnvelope` + the Jev pair with the (band, yaw-time) deadband in `quilt_engine/`, one example `PatchManifest`, and the two-process file-drop demo in `examples/two_process_demo.py` (stdlib only). v0.1 gives readings a vector: a numeric reading carries a `trend` derived from the previous reading of the same cell and can project itself a short, horizon-capped distance into the fog; the receiver may form its expected course from that projection, and every decision records the projection it used — or refused. The scaffolding synthesizes two incompatible layouts proposed in the Gemini conversation rounds (see [ARCHITECTURE.md](ARCHITECTURE.md)) into one — that synthesis is a liaison decision, recorded here so a builder agent does not have to re-derive it.

**v0.2 built (2026-10-22): payload-transfer agreement (gap 2, deepened).** A `payload` transmission kind carries an actual payload (bytes or a JSON value) plus its hash, a declared size, and the governing contract identity. Booking is two-phase — OFFER (SEND/RECEIVE after hash + size verification) then SETTLE — and only settled payloads enter derived state, as a fold of the ledger. A tampered payload is disputed with the receiver's own computed hash, the disagreement is kept verbatim on both sides, the id can never settle, and a corrected payload travels under a new transmission id. The demo gained a payload scenario (`--scenario payload`, or `all`): settle end-to-end, left open in both books, tamper disputed. See [V02-REPORT.md](V02-REPORT.md). Stdlib only.

**v0.3 and v0.3.1: contract versioning.** A contract's version is the SHA-256 of its statement, a revision is itself a crossing that both books must record, and a settled thing stays settled under the version it cited. An audit of v0.3 found six faults beneath a green test suite; v0.3.1 closed them. See [DESIGN-V03](DESIGN-V03-contract-versioning.md), [CC1-AUDIT](CC1-AUDIT.md) and [FIX-REPORT](FIX-REPORT.md). The next idea, forecasts that carry their own width, is a design note only: [DESIGN-V04](DESIGN-V04-fog-prediction.md).

**Not yet.** `engine/` and `distill/` are empty, the judges are small deterministic stand-ins, and several SPEC clauses are unmet or only partly met. [docs/conformance.md](docs/conformance.md) goes through them one row at a time.

## Spec of record

The architecture is specified in **[beam-quilt](https://github.com/SuperInstance/beam-quilt)** — this library is built to its [SPEC.md](https://github.com/SuperInstance/beam-quilt/blob/main/SPEC.md) ([how far it gets](docs/conformance.md)), not this README and not the Gemini proposals. Where anything in this repo and the SPEC disagree, the SPEC wins.

Companion repos in the same programme:

- **beam-quilt** — the design study and the spec (source of truth).
- **continuum-runtime** — process supervision / runtime concerns (out of scope here).
- **chrono-tensor** — the time, logging, and flight-recorder layer (out of scope here).

## Build order

1. `TransmissionEnvelope` + `JevPair` (core + seams) — see [BUILD-BRIEF.md](BUILD-BRIEF.md).
2. One Markdown/JSON `PatchManifest`.
3. Two processes passing a transmission through the arbitrator, demonstrating accept / refuse / deadband with no shared memory.

## Reading order for a builder

1. This README.
2. [ARCHITECTURE.md](ARCHITECTURE.md) — what each module is, what not to build, confidence per module.
3. [BUILD-BRIEF.md](BUILD-BRIEF.md) — the v0 build and its acceptance tests.
4. beam-quilt SPEC.md §§1–3 — the rules the code is tested against.
