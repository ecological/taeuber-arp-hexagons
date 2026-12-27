# A forced trapezoid on a short straight gap

Fix area 432 or 576 in unit triangles, and board side 48. At any stage of a partial packing consider a maximal straight boundary segment of the open uncovered region with a convex gap at both endpoints. The adjacent open wedge at each endpoint is either 60 degrees (acute) or 120 degrees (obtuse). If other wedges also meet that vertex use only the wedge belonging to this side.

Each future tile touching the relative interior of this segment in positive length has an entire side on it. Indeed it cannot extend past a convex corner. The tile sides partition the segment. Call a tile side AA, AO or OO according to the angles at its two ends, ignoring order. At each internal subdivision point, two adjacent tile angles must sum to at most 180 degrees. Thus at least one is acute. A third tile may touch the line only at a point, without changing this necessity.

Let x, y, z count the AA, AO and OO sides on the segment, and let e be the number of acute gap endpoints. Counting acute angles gives
\[
 2x+y\ge x+y+z-1+e,\qquad x-z\ge e-1.
\]
In particular, two acute endpoints force a tile whose boundary side has two acute ends. Such a tile is a trapezoid, possibly a triangle. In the coordinate system with the left end at the origin and the side on the positive x axis, its two acute ends force the inequalities x ≥ 0 and x+y ≤ w, with y ranging from 0 to h. Its area is h(2w−h), where h ≤ w. Enumerating the divisors gives the following pairs (w,h).

- Area 432 admits (21,18), (24,12), (31,8), (39,6), (56,4).
- Area 576 admits (24,24), (25,18), (26,16), (30,12), (40,8), (51,6), (74,4).

Write m for the least AA length, 21 or 24 respectively. With two acute endpoints and segment length below 2m, exactly one AA must occur and no OO. All the AO sides to its left face left with their acute ends, and all to its right face right with their acute ends. This follows from equality in the count of acute angles. With one acute endpoint and length below m, every side must be AO, with acute end toward the acute gap endpoint. The opposite endpoint of the gap cannot be split at this edge.

For an AO side of length w with acute left end, the tile has 0 ≤ x ≤ w, 0 ≤ y ≤ h and x+y ≤ w+h−d with 0 ≤ d < h, d ≤ w. Its area is 2wh−d². Congruence among these shapes and the AA shapes is classified by the unordered pair of incident side lengths w,h at an acute vertex and the clip d. Two-acute-ended shapes have the same unordered incident pair at each acute vertex. A triangle has d=h=w. Thus every class contributes at most one of its allowed widths to this segment. The script sides.py computes necessary subset sums using the classes once each and the number of AA sides. Deleting already used classes can strengthen the tests.

## Excluded short gaps before deleting used classes

| Area | Two acute endpoints | One acute endpoint |
|---|---|---|
| 432 | 1 through 20, 22, 23, 26 | 1, 2, 5 |
| 576 | 1 through 23, 27 | 1, 2, 3, 7 |

A 21- or 25-unit gap with both endpoints acute at area 432 forces the (21,18) trapezoid. At area 576, two acute ends at length 24 force a single 24-triangle and lengths 25 or 26 force the corresponding sole trapezoid. For implementation after placing a side of length w along an exposed edge of length L, classify the remaining gap of length L−w by the far tile angle (supplemented) and the opposite gap angle. A zero remainder needs no test. Use this only when the entire segment really is exposed with no intermediate corner.

## Consequence at the six board corners

At least one board corner must be covered by one tile occupying both unit sectors. Otherwise each corner splits into two acute corners of tiles, so all six board sides require an AA tile by the same counting argument. Only four AA classes fit on a board side of length 48 at area 432, and only five at area 576. A trapezoid has only one AA side. A 24-triangle in the latter case cannot contribute to two distinct sides. The three outer normals of a triangle are 120 degrees apart, ruling out adjacent board sides. For nonadjacent nonparallel board sides their lines meet outside the board, whereas the corresponding triangle sides would meet at a vertex in the board. Therefore six different classes would be required, impossible. This permits normalization at an unsplit outer corner for both hard counts.

## Stronger count of unsplit corners

Give each unsplit board corner score 0, 1 or 2 according to the number of its two incident tile edges whose far endpoints are acute. If u corners are unsplit, summing the edge inequality around the board gives total AA sides at least 6−2u plus the total OO sides, because exactly 2(6−u) board-side endpoints are supplied by acute tile angles. No OO side spans a whole board edge in these two cases. Indeed its bottom length would be 48 and parameters c,u' both positive in the form 2(48+c)h−c²−(h−u')² with 1≤c,u'≤h, 48+c≤96, 48+u'≤96. The direct check at the end of sides.py finds none. Hence every OO side incident to an unsplit board corner is counted at most once in the 2u incident edges. Writing S for the sum of the scores, there are at least 2u−S such OO edges. Therefore at least 6−S AA sides are necessary, implying S≥2 at area 432 and S≥1 at area 576. One may always normalize at a positive-score unsplit corner. If the only such corner at area 432 has score two it is a parallelogram, since both other incident angles are acute and the opposite arc has turn only 60 degrees left.
