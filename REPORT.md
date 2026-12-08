# Can Distance Duality Violation Save Late-time Solutions to the Hubble Tension?

[2607.08654v1](https://arxiv.org/abs/2607.08654v1) · Review 0.1.0-rc2

**Technical finding — not externally confirmed.** Even accepting the reported Hubble scale, the tests at fixed calibrations cover specific propagation models. They do not establish the universal exclusion in the abstract.

**Limit:** The empirical Hubble scale and exclusion strength remain uncertain. Other observations constrain the alternatives; no viable resolution of the Hubble tension was demonstrated.

## Checked scope

- Even accepting the reported Hubble scale, the tests at fixed calibrations cover specific propagation models. They do not establish the universal exclusion in the abstract.

Not checked: The intercept reconstruction remains uncertain, so the empirical Hubble scale can change.; The geometric constraint depends on an incompletely reproduced estimate of the distance factor.; The combined exclusion strength is conditional on the distance inputs and their treatment.; The external data selection and covariance were not fully traced. Even accepting the reported values leaves the scope argument intact.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| C9: Abstract, Figure 3 and Discussion — Even accepting the reported Hubble scale, the tests at fixed calibrations cover specific propagation models. They do not establish the universal exclusion in the abstract. | argument\_review | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md), [source-passages.json](source-passages.json) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude performed the initial check. Codex carried out the separate check and critique. This technical observation has no external confirmation.

Tools: Claude; Codex. Human involvement: Owner selected the scope..

## Replay

~~~sh
python3 reproduce.py main.tex
~~~

Python 3.14. Extract main.tex from the original arXiv v1 source archive and supply its path.. This locates the cited text and verifies source identity; assessing the inference requires reading those passages.
