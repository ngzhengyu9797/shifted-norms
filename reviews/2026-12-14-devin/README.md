# Independent AI readings, 14 December 2026

Two fresh AI readers (Devin sessions) each derived a result from the problem statement alone, froze the attempt,
and only then audited the derivations in `docs/`. A third session wrote the M1 report in the original project.
All three are automated; no human has reviewed this material, and the parent session that wrote the
consolidated report had already seen the expected answers.

Start with [CONSOLIDATED_REPORT.md](CONSOLIDATED_REPORT.md). It labels every result as proved (and by whom),
finite check, model, simulation, rerun or not checked, and lists the open items.

| Directory | Content |
|---|---|
| `ideal-index-first-pass/` | Independent proof of the index identity and short-shift bounds, frozen before any exposure |
| `ideal-index-second-pass/` | Audit of `docs/ideal-index.md` and `docs/short-shifts.md`; reconciliation of the two sets of bounds; prior-art notes |
| `modular-correction/first-pass/` | Independent derivation and prototype of the correction, frozen before any exposure |
| `modular-correction/second-pass/` | Audit of `docs/correction.md` and `lift.py`; reruns; prior-art notes; change to the admitted key law |

The frozen files are byte-identical to what the readers attached; each directory's SHA-256 list verifies. The file names the readers used for the
audited documents (`derivation.md`, `M1-follow-up/`, `M1-correction/`) refer to the packages they were sent, which
correspond to `docs/` and `experiments/` here.

Not covered here: any derivation added to this repository after 14 December 2026. No security, novelty,
population-frequency or deployment claim is made.
