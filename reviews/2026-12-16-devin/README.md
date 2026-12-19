# Independent AI readings, 16 December 2026

Four AI readers reviewed the drafts in [`research/prior-audit/`](../../research/prior-audit/) at commit
`6aa893b` and the local-orders study on the `review/local-orders` branch (`c076e5d`). Each froze a blind first
pass from the base revision `9917e68` before it was shown the corresponding draft.

Start with the [consolidated report](CONSOLIDATED_REPORT.md). It labels each result by who proved it blind,
who only audited it, and what is a finite computation or a model, and it lists the open obligations.

This is automated work with no human review. It makes no security, novelty, priority, cost or deployment
claim, and it does not justify a change to any generator or parameter set. All probabilities are for the ideal
rounded-normal law before the Gram–Schmidt filter.

| Folder | Topic | First pass | Second pass |
|---|---|---|---|
| `termination/` | termination and integer sizes of the scaled solve | `first_pass/FIRST_PASS.md` | `second_pass/SECOND_PASS.md` |
| `shift-sets/` | fixed integer shift lists | `first-pass-ideal-index/FIRST_PASS.md` | `second-pass-ideal-index/SECOND_PASS.md` |
| `bounds/` | two-sided short-shift probabilities | `first_pass/FIRST_PASS.md` | `second_pass/SECOND_PASS.md` |
| `m2/` | local orders, the four OpenAI manuscripts, and all three topics above | `first-pass-frozen/first-pass/FIRST_PASS.md` | `final-review/M2_FINAL_REPORT.md` |

The files are historical records, preserved as the readers submitted them. Some scripts and command logs name
absolute paths on the readers' machines; run them in a separate working copy. To verify the manifests from
this folder:

    for d in termination/first_pass termination/second_pass bounds/first_pass bounds/second_pass \
             shift-sets/first-pass-ideal-index shift-sets/second-pass-ideal-index \
             m2/first-pass-frozen/first-pass; do (cd $d && sha256sum -c --quiet SHA256SUMS); done
    (cd m2/final-review && sha256sum -c --quiet SHA256SUMS_ALL)
