# Perfect hexagons at every count from 73 onward

[Randal S. Pope, research draft](Perfect_Counts.pdf) · [LaTeX source](Perfect_Counts.tex) · 26 December 2026

Choose the **number of tiles** and allow the side to vary. A perfect partition of a regular lattice hexagon uses equal-area convex polyiamonds with no two congruent, even after reflection. Section 1 normalizes the area of a unit hexagon to 3. A common dilation converts rational coordinates to the triangular grid.

1. Every integer count from 73 onward occurs. All but at most two pieces can be parallelograms except possibly at 75, where the supplied construction has four pentagons.
2. From 677 onward the minimum number of non-parallelograms is exactly zero for multiples of three, one for other squares and two otherwise. These are sufficient thresholds. The proof does not determine the first possible count or the smallest possible side.
3. For any rational centrally symmetric convex polygon, the counts realizable perfectly by parallelograms alone are eventually the multiples of an explicit divisor. For side lengths a, b, c, a, b, c in triangular-grid directions, this is (ab + bc + ca) / gcd(ab, bc, ca) after clearing denominators.

## See all three cases on one board

Run `python3 consecutive.py`. The checker verifies all three perfect partitions on a common outer hexagon whose integer side has 312 digits. Only the number of parallelograms stays fixed. The individual shapes and areas change across rows.

| Total pieces | Parallelograms | Other pieces |
|---:|---:|---|
| 1,443 | 1,443 | None |
| 1,444 | 1,443 | One regular hexagon |
| 1,445 | 1,443 | Two pentagons |

For any finite selection of attainable counts, the least common multiple of the individual sides works. This observation gives no bound for a prescribed side.

## Reproduce the proof checks

Use Python 3.10 or newer from this directory with assertions enabled. The checks use the standard library. The larger runs may take several minutes.

```sh
python3 prove.py
python3 effective.py
python3 second/all_counts.py
python3 zonogon.py
python3 consecutive.py
```

- [Theorem 1](prove.py) verifies 80 integer boards from 73 through 152, then 8,847 plans and 40,472,076 parallelogram signatures through 8,999. The argument from 9,000 onward is on page 4. A second run uses `python3 prove.py 170141183460469231731687303715884105727`.
- [Theorem 2](effective.py) covers every root k from 28 to 1,099 with 3 not dividing k. It verifies 715 schedules and 295,369,731 parallelogram signatures. At k = 29 the unit hexagon is shifted by three in the first lattice coordinate. Pages 8–11 give the geometry and prove the [rule for the labels](schedule.py) for every eligible k from 1,100 onward.
- A parallelogram with side lengths x and A/x is determined up to congruence by their sum because their product A is fixed and the grid angle is fixed up to supplement. Equal rational sums would remain equal modulo the test integer. All denominators are checked for invertibility. Distinct modular sums therefore certify distinct shapes.
- The [second argument](second/all_counts.md) for Theorem 1 shares the seed and four-region geometry. Its independent program checks 1,464 small cases and 4,853 polynomial signs. The [nonregular example](zonogon.py) verifies 143 parallelograms for the hexagon with sides proportional to 1, 2, 3, 1, 2, 3.

## Generate coordinates

```sh
python3 hexagons.py 154 > board.csv
python3 check_board.py board.csv
python3 effective.py 29 shifted.csv
python3 check_board.py shifted.csv
python3 zonogon.py nonregular.csv
```

Use the first generator for any count at least 73. Use the second with the square root of the desired piece count for a one-exception board. The older ring.py contains the centered layout and an optional small search. The files can grow quickly. Each regular-board row gives the count, side, piece number and three pairs of tight bounds on x, y and −x−y in a 60-degree basis. The [reader](check_board.py) reconstructs hulls and verifies containment, areas, uniqueness of vertex-distance multisets and signed boundary cancellation. It additionally tests all pairs of interiors up to 500 pieces. Use zonogon.py itself for the nonregular boundary.

## Attribution and scope

[CazzoKenny](https://github.com/cazzokenny/Sophie-Taeuber-Arp-Problem/tree/952d5c1/research/papers) gives the 75-piece board in Study 03, counts coprime to six from 73 in Study 07, and the boundary argument leading to the square obstruction in Study 19. [wxhbjsdfz-cell](https://github.com/wxhbjsdfz-cell/sophie-taeuber-arp/tree/6ae63ad/perfect-parallelograms) supplies the all-parallelogram result for every multiple of three from 153 and the column recurrence. The [24-rectangle seed](https://github.com/platers/mondrian-problem/blob/9d2c7c6/perfect/solution24.csv) is due to Victor Tao (platers) and contributors. Both CSV copies use the [included MIT license](SEED-LICENSE.txt).

The draft extends this work to the missing even residue classes and finite cases, constructs the single exceptional tile at square counts, and gives simultaneous rational refinement for the general divisor theorem. See Section 9 for further credits. The draft was developed with extensive OpenAI Codex assistance and is offered for independent review. No priority or formal verification claim is made.

Rebuild the paper with `tectonic Perfect_Counts.tex` and Lato installed. Both figure PDFs are included. Regenerating them with figures.py requires ReportLab.
