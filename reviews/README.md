# Review history

The [December 14 report](2026-12-14-devin/CONSOLIDATED_REPORT.md) records the questions that were open when the two AI readers finished their work. The [original review package](2026-12-14-devin/README.md) and its checksum lists are preserved as submitted.

## December 16 follow-up

Three later mathematical drafts address questions raised by the earlier work. **The December 14 readers did not review these drafts.** Independent proof review and literature priority remain open.

| Question | Proposed result | What remains to check |
|---|---|---|
| Does the exact scaled solver terminate, and how large can its intermediate coefficients get? | [Termination and coefficient bounds](../research/prior-audit/termination.md) treats open item 1. It counts one exact rounding per nontrivial degree and bounds the exposed integer sizes. | Verify the bound against the code, including the scalar base case. Runtime and library scratch space are separate. |
| Which fixed integer lists recover the full ideal index? | [Arbitrary shift sets](../research/prior-audit/shift-sets.md) extends the consecutive-list result to a proposed necessary and sufficient condition at every prime. | Check the converse at nonsplit primes, global coprimality in the construction and prime-power multiplicities. |
| How often does combining shifts help? | [Two-sided probabilities](../research/prior-audit/bounds.md) addresses the pre-filter part of open item 3. It bounds the event that every separate shifted test fails while the combined certificate succeeds. | Review the Fourier budget, signed truncations, common-ideal exclusions and conditioning. The Gram–Schmidt-filtered law remains open. |

The [reproduction guide](../research/prior-audit/README.md) links the computations and the two additional replay checks related to items 6 and 7. A matching digest or numerical endpoint verifies a computation only. These results do not establish security or justify a change to the generator.

## Independent readings of the follow-up drafts

Four AI readers have since reviewed the three drafts and the local-orders study, each after freezing a blind first pass. Their [consolidated report](2026-12-16-devin/CONSOLIDATED_REPORT.md) and [files](2026-12-16-devin/README.md) are preserved as submitted. They found no mathematical error, request a few wording corrections, and list what remains open, including any statement about the Gram–Schmidt-filtered law. These are automated readings without human review.

## Independent review protocol

For a fresh derivation, use the [base revision](https://github.com/ngzhengyu9797/shifted-norms/tree/9917e68d0697fbd77746a21d2d7c385cca7d7511) first and record what was read. Freeze the derivation and numerical results before consulting the December 16 drafts. Keep evidence from the ideal rounded-normal distribution separate from filtered or implementation-specific data.

The follow-up files are reproduced byte for byte from [the December 16 draft](https://github.com/ngzhengyu9797/shifted-norms/tree/c076e5db8606ca1b9023f55e994751162f4a8aa1/research/prior-audit). The separate local-orders study on that branch is outside this review.

## Reproducing the archived comparison

The December 14 files are historical records. Several scripts write to fixed output names and one expects absolute input paths from the original machine. Running those scripts in place can replace the archived evidence. For the 103-row partition, run this command from the repository root with Python 3.10 or later.

    python3 -B reviews/replay/partition.py

The [runner](replay/partition.py) verifies the original script and the [public P4 summary](replay/p4_refusals_summary.json) by SHA-256. It redirects two paths in a temporary copy of the script, stages the original input records there and compares the new report byte for byte with the archived one. The summary is an exact copy of [the parent project's public experiment record](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe/extract/p4_refusals_summary.json). The comparison checks recorded solutions and classifications. It does not regenerate 103 solves.

To verify all four original manifests from the repository root, run the commands below. For other experiments, use a separate working copy and check their environment and path assumptions first.

    cd reviews/2026-12-14-devin
    (cd ideal-index-first-pass && sha256sum -c SHA256SUMS)
    (cd ideal-index-second-pass && sha256sum -c SHA256SUMS)
    (cd modular-correction/first-pass && sha256sum -c SHA256SUMS.txt)
    (cd modular-correction/second-pass && sha256sum -c SHA256SUMS_SECOND_PASS.txt)
