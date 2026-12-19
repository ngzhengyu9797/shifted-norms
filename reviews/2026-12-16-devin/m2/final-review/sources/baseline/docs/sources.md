# Sources, attribution and limits

## Research context

The [research history](research-history.md) connects each result to the observations and experiments that prompted it.

This collection grew out of the [post-quantum research archive](https://github.com/ngzhengyu9797/pqc-research-archive). The motivating goal is forward secrecy for offline first messages under a reusable public key. The arithmetic question arose during setup experiments. No result here establishes forward secrecy, receiver availability, secure erasure, or a concrete security level relative to ML-KEM.

The research used AI assistance from OpenAI models and Devin for exploration, derivations, code and review. Several checks share sources or methods. Separate computations by one assistant are reproducibility checks. They do not constitute independent human review. The contributor roles and priority of each mathematical result still require confirmation before a publication makes authorship or novelty claims.

## Earlier work and what to compare

1. Thomas Pornin and Thomas Prest, [*More Efficient Algorithms for the NTRU Key Generation using the Field Norm*](https://eprint.iacr.org/2019/015). The distinction between solvability and success of the recursive norm solver predates this project. In the degree-four example attributed to the paper, $f=X-2$, $g=9X^3+X^2$, $F=X$, $G=X^2+2X+4$. Direct substitution gives $fG-gF=1$ despite the common scalar factor 17. [The tests](../tests/test_correction.py) reproduce this example. Check the revised text directly in a literature review. The archived M1 search relied on excerpts.
2. Andrea Ferraguti and Giacomo Micheli, [*On the Mertens–Cesàro theorem for number fields*](https://arxiv.org/abs/1409.6527). Compare the limiting density of coprime tuples with the specific finite-width rounded-normal law here. A density in expanding boxes does not give the required conditional probability.
3. [Falcon documentation](https://falcon-sign.info/) and the [Python reference code](https://github.com/tprest/falcon.py/tree/5145a818c9512b4a443507d3375e75dae3076af6) supply the context for the tower solver. FLINT provides established arithmetic routines. Only the measured substitution in this prototype is reported here.
4. The [OpenAI ERH manuscript, Appendix A.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11501-L11522) was explored as a possible tool for split-prime counts. At the cyclotomic field of conductor 4096 the sufficient condition for the dyadic interval depends on an unspecified constant. The elementary sieve in [the short-shift note](short-shifts.md) avoids reliance on that manuscript. The research question was prompted partly by that exploration. No result here verifies ERH or attributes the shifted-norm construction to that manuscript.

## Project revisions

| Material | Reference |
|---|---|
| Pilot with original solver refusals | [P3 at c714900](https://github.com/ngzhengyu9797/pqc-research-archive/blob/c714900/puncture/burn/ibe/PILOT3_N2048.md) |
| Four-slot project, shear method and setup v1 | [Archive at c57941c](https://github.com/ngzhengyu9797/pqc-research-archive/tree/c57941ccc246366fd79222036d00f674723c58af/puncture/burn/ibe) |
| First M1 derivation | [Frozen note at b6c619f](https://github.com/ngzhengyu9797/pqc-research-archive/blob/b6c619f51b992167292ab17e5fc31e0b80aa36ab/puncture/burn/ibe/m1/session/FROZEN_DERIVATION.md) |
| M1 model, prior-art leads and limitations | [Report at 02c5b4f](https://github.com/ngzhengyu9797/pqc-research-archive/blob/02c5b4f5747b2a82bd7da2aa73f245803ec2524a/puncture/burn/ibe/m1/session/M1.md) |

P2, P3 and P4 identify pilot revisions in the parent archive. C0–C3 are the parent's setup certificate checks. There is no need to access those external repositories to run the local example, proofs' numerical checks or 103-input replay.

## Questions of priority

The fixed-divisor reduction via finite differences, local valuations, prime avoidance, Bézout identities and centering are standard mathematical tools. A useful literature search would ask which combinations and specializations are already known. Search for fixed divisors of binary norm forms, norm ideals and content, exact and approximate NTRU solvers, modular descaling of Bézout solutions, syzygies of unimodular pairs, and rejection probabilities at finite Gaussian width. Track theorem numbers, versions, input distributions and distinctions between algorithmic and mathematical results.

The current material supports a research draft. No claim of first discovery, patentability, peer review, formal verification or production readiness is made.
