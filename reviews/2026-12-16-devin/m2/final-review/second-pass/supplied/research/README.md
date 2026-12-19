# Research notes for independent review

**If you are reviewing blind, start with [the problem statement](REVIEW_BRIEF.md) and freeze the first pass before opening the other files.**

These are AI-assisted mathematical research drafts accompanying the public shifted-norm experiments. They have not been independently verified by a human. The branch adds notes, checks and their outputs only. No experiment changes the KEM or its admitted key distribution.

| Question | Research draft |
|---|---|
| How do repeated rational prime factors arise in the recorded norm gcds? | [Public examples and computation](local-orders/README.md) |
| Can we bound the proportion due to a high order at one place? | [Proposed prime-power comparison](local-orders/local-orders.md) |
| Does OpenAI's Beal release supply a stronger inequality for this project? | [Relevance test and limitations](local-orders/paper-comparison.md) |
| Which shift lists recover the full ideal index, how large can the solver integers get, and how often does combining shifts help? | [Earlier independent review and reproduction guide](prior-audit/README.md) |

From this directory run the following command to verify all the accompanying files before replaying them.

    sha256sum -c SHA256SUMS

The checks target the [original repository state](https://github.com/ngzhengyu9797/shifted-norms/tree/9917e68d0697fbd77746a21d2d7c385cca7d7511). The two directories each include instructions. Timings of the optional full solver runs vary between machines.
