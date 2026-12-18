# PC-90284 | Perpendicular binary lenses

[Problem and earlier partial](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674) · [Proof](proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Output](check_output.txt)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for guidance and computational resources. Research, proof, verification and writing with OpenAI Codex (gpt-6.3-astra xhigh).

**Partial result.** Two perpendicular binaries with equal masses within each pair, and the source at their common midpoint, produce at most 29 nondegenerate images. The upper bound is 25 under either mass inequality (1), and that bound is attained. This leaves open both sharpness of 29 for the perpendicular family and the 31 versus 33 question for general lenses.

The proof builds on the axis decomposition idea in [Besevic, §3](https://hexagonmath.org/pdf/2611.01508v2), for a different geometry. It uses signed component ratios, a quartic, and an obstruction combining the crossing derivative with both coordinate signs. See [Jung, Theorem 9 and §5](https://doi.org/10.5281/zenodo.25340120) for the collinear case and global question.

## Reproduction

The proof is analytic. No platform checker. Optional exact checks with Python 3.12.3 and SymPy 1.14.0:

~~~sh
python3 -B submission/check.py
python3 -B submission/audit.py
~~~

The first checks identities and all coefficient lists. The second eliminates a coordinate from the original equations for three finite examples, following the [projection criterion](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/d635ddcd35ef80ada3f6813787d0d8567f032742/lensplane/criterion.md). Neither script verifies the entire proof. [Selected technical session events](trace/actions.jsonl): UTC timestamps, edited action labels, draft code, proof stages and shortened outputs. Intermediate attempts include errors superseded in the paper. Private context and unrelated work omitted. Blank output denotes no retained text.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
