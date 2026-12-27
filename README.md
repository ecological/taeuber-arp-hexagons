# The Sophie Taeuber-Arp problem

**Randal S. Pope** · 26 December 2026 · Research notes for independent review

[Érika Roldán’s problem](https://arxiv.org/abs/2612.12915) asks how close the areas can be when a lattice hexagon of side $n$ is cut into at least two pairwise noncongruent convex polyiamonds. Reflected copies count as congruent. Area is measured in unit triangles.

| Question | Result | Evidence |
|---|---|---|
| How small can the area difference be for every prescribed side? | $S_\triangle(n)\le 6000n^{2/3}$, with largest-to-smallest area ratio at most 12 in the same construction | [Proof](Honeycomb.pdf) · [LaTeX](Honeycomb.tex) |
| How small can a perfect hexagon be? | Every integer side through 49 is excluded, giving $50\le n_{\rm perfect}\le504$ | [Computer-assisted argument](Perfect_side.pdf) · [LaTeX](Perfect_side.tex) |
| Which piece counts occur in a perfect partition when the side can vary? | Every count from 73 onward. From 677 the minimum number of non-parallelograms is determined by divisibility by three and square status. | [Proof](counts/Perfect_Counts.pdf) · [Checks](counts/) |

## A construction for every count from 73 onward

For a count of at least 677, multiples of three require no exceptional pieces. Among all other counts a square requires one regular hexagon, and a nonsquare requires two exceptions, realized by pentagons. For example, a single common side admits 1,443, 1,444 and 1,445 pieces with exactly 1,443 parallelograms in each partition. These are sufficient thresholds. See the [count note and prior work](counts/) for the construction, the smaller cases and the extension to other centrally symmetric polygons.

## A weighted honeycomb

![Two triangular-lattice hexagons of side 231 with the same orientation, before and after aligning the sites to the board](proof/compare.svg)

*Side 231 at two spacings. The clipped example on the left has 79 tiles, the smallest of area 20. Aligning the sites with the board gives 43 tiles on the right, the smallest of area 1,904. Orange denotes quadrilaterals, lilac pentagons and teal hexagons.*

Rational spacing fits the board. A fractional correction to each weight keeps the interfaces integral. A distant pair of interior hexagons has four independent support constraints after fixing translation. The boundary cells have only two but there are fewer of them. The asymmetric Lovász local lemma avoids all congruences simultaneously.

The construction attains the optimal orders $\Theta(n^{2/3})$ for the least possible maximum tile area and $\Theta(n^{4/3})$ for the greatest possible number of tiles. Whether the **minimum defect** stays bounded independently of $n$ remains open.

## Perfect partitions through side 49

[Roldán’s companion record](https://github.com/ErikaRoldanRoa/sophie-taeuber-arp-problem/blob/601324d454173ce5c0462810a28e3c0ddce0867c/README.md) reports searches through 38 and a side-504 construction by CazzoKenny. This repository covers the 1,027 proper-divisor cases through 49. The class inventory excludes 755. The other 272 require placement searches. The two outstanding cases at side 48 were completed as follows.

| Pieces | Common area | Exhausted starts | Search nodes |
|---:|---:|---:|---:|
| 24 | 576 | [159](search/ordinary576.csv) | 12,115,287,821 |
| 32 | 432 | [22](search/positive432.csv) | 2,493,138,399 |

For 32 pieces, a boundary angle count reduces 121 possible starts to 22. The exact least side remains unknown. A result marked `limit` is inconclusive. The [baseline table](search/previous/summary.csv) records the state before these two cases were finished.

## Check the work

Download the [source archive](https://github.com/ecological/taeuber-arp-hexagons/archive/refs/heads/main.zip), extract it, then run the following from its root with Python 3.10 or newer.

```sh
python3 verify.py
```

Run the [separate count checks](counts/#reproduce-the-proof-checks) for the perfect-count and exception theorems. The root command checks file integrity, the numerical estimates, five explicit partitions totaling 72,347 tiles, the inventories, and the coverage of the search records. It does **not** repeat the long traversals. The [reproduction guide](REPRODUCING.md) provides commands for a full rerun and for testing individual branches. The checks include a separate polygon validator and reconstructed placement tests. An independent complete replay is welcome.

## Context and disclosure

The [paper](https://arxiv.org/abs/2612.12915) and its [companion record](https://github.com/ErikaRoldanRoa/sophie-taeuber-arp-problem/blob/601324d454173ce5c0462810a28e3c0ddce0867c/README.md) give the questions and context. The defect note builds on earlier work on sublinear defect and affine diagrams. See page 6 for credits, including the $5/6$ constructions. These notes make no claim to priority or external peer review.

I used OpenAI Codex extensively in developing the mathematics, implementing and running the searches, checking the arguments and preparing the notes. Corrections, independent reproductions and pointers to earlier results are welcome in [Issues](https://github.com/ecological/taeuber-arp-hexagons/issues).
