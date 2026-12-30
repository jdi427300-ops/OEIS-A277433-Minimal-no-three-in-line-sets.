# 26 × 26 · 13 ≤ a(26) ≤ 22

[English guide](../../README.md#26--26-research-guide) · [中文导览](../../README.zh-CN.md#26-阶研究导览) · [Zenodo](https://doi.org/10.5281/zenodo.25689978)

The original 26-grid files remain in their published locations. The [catalog](../../catalog.json) contains twelve inequivalent 22-counter placements. [Integer weights](../../lower/LOWER.md) exclude sets of up to eleven points. Whether 21 suffice remains open in this work.

[Round 13](../../research/round13/NOTE.md) excludes 12 points. [Round 15](../../research/round15/NOTE.md) gives two necessary conditions for 13 points.

[English paper](../../research/Grid26-EN.pdf) · [中文论文](../../research/Grid26-ZH.pdf) · [Interactive proof](../../research/round13/board.html)

![Twelve inequivalent placements](../../catalog.svg)

Run from the repository root using Python 3.10+ and Lean 4.12.0.

```sh
python -B verify_catalog.py
python -B research/round13/check_all.py
lean -s65536 upper/Grid26.lean
```

[Upper bound](../../upper/README.md) · [Restricted searches](../../analysis/NOTES.md) · [Research rounds](../../research/)
