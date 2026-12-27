# Reproducing the two bounds

The source for [the defect construction](Honeycomb.pdf) and [the perfect-side search](Perfect_side.pdf) is included alongside the notes. The nine-piece control at side 504 is based on the example by CazzoKenny cited in the notes.

## First pass

Extract the archive. Use Python 3.10 or later, with assertions enabled. Start in its root. Run the checksum test before changing or regenerating files.

~~~sh
python3 verify.py
~~~

This verifies the manifest, examples, class and rank inventories, the boundary edge inventories, the archived earlier summaries and all 181 conclusive starting positions. It also checks the positive-control geometries. Log review is not a substitute for a full search replay. The historical summary inside search/previous/ leaves 24 and 32 open by design. The top-level verifier combines that baseline with the two new searches. The final result is exclusion through 49 and a known example at 504. Nothing here certifies the least side exactly.

## Repeat all placement searches through side 49

The following commands start from the repository root. The first job reruns the 270 baseline placement cases. The second reruns the remaining two cases in the public manifests. Both jobs use uncapped searches. The side-40 search runs in a single process per area in the baseline rerun. Its original logs used six groups for the largest case. Expect substantial CPU time. These commands are for verification and reproduce the same algorithms.

~~~sh
(cd search/previous && python3 replay_baseline.py --all --workers 4) > baseline-rerun.log
(cd search && python3 replay.py --portable --workers 4) > side48-rerun.log
~~~

To check one side cheaply, use `python3 replay_baseline.py --side 49` from search/previous/. On side 48 that script skips the two separate rank searches by design. Verification and search replay use no third-party Python packages. C++ compilation requires GCC with libstdc++.

## Geometry

Run these commands in proof/.

~~~sh
python3 hostile.py
python3 bounds.py
python3 certify.py examples/*.csv
python3 aligned.py 10000 108 /tmp/hexagon10000.csv
python3 certify.py /tmp/hexagon10000.csv
~~~

The optional hostile checks concern an earlier unaligned integer-step variant of the diagram. They test empty cells and conditioning under clipping. The aligned proof is self-contained. The bounds program checks exact rational inequalities and a finite sample of aligned lattice geometries. The generator takes side n, sublattice radius m, output file, optional seed (17) and optional round cap (1200). The five pairs (n,m) are (231,6), (1000,21), (4096,60), (10000,108) and (32768,237). The small parameter pairs are empirical demonstrations. A failure at an arbitrary spacing or seed does not test the asymptotic existence theorem. The aligned log columns are n, m, U, count, smallest area, largest area, defect, number of quadrilaterals, number of hexagons, completed redraw rounds and redrawn pairs.

CSV rows give n, tile number, area and paired low/high bounds for x, y and z = -x-y. The independent checker reconstructs all vertices by pairwise line intersections. It computes areas by determinants and compares cyclic edge words with reversals. Cancellation of directed interval endpoints on all supporting lines after subtracting the board proves equality of the oriented boundaries. Hence the difference in covering multiplicities is constant away from the edges and zero in the exterior. This excludes holes and positive-area overlaps. The comparison file old231.csv is an illustration of the earlier unaligned construction.

## Replay the side-48 searches

Run in search/. GCC 14.2 with libstdc++ was used. The fast production build needs x86 AVX-512BW and VL. The scalar replay option avoids those CPU-specific instructions using a generated copy of the placement routines. GCC and its C++17 headers are still required. Use a new extraction for reruns since some commands regenerate outputs.

~~~sh
python3 audit.py
python3 sides.py
python3 replay.py --portable --area 432 --ranks 1 6
python3 replay.py --workers 6 --strict > full-replay.log
~~~

For full scalar replay, replace the final command with the following.

~~~sh
python3 replay.py --portable --workers 6 > full-scalar.log
~~~

The full traversals are substantial. The production runs use 14,608,426,220 conclusive nodes. Sorting ties on one template coordinate can change traversal order, node counts and internal template and class identifiers between standard libraries. Corner ranks depend only on their coordinate tuples. The default replay requires exhaustion and matching root tuples. The optional strict flag also requires the same node count. Run a whole order with the same implementation of sorting when comparing stored internal indices.

The actual solver arguments are side, per-rank node cap (0 means unlimited) and common area. Supply one zero-based rank per line on standard input. Always pass one of the two specified areas and start a fresh process for a different area. The optimized code assumes the sizes of these particular inventories. An individual root can be rerun as follows.

~~~sh
g++ -O3 -march=native -std=c++17 v2.cpp -o ordinary
echo 91 | ./ordinary 48 0 576
g++ -O3 -march=native -std=c++17 score.cpp -o positive
echo 18 | ./positive 48 0 432
~~~

Each TSV file adds area before the program output. The remaining columns are rank, nodes, result, processor seconds, internal template index and class index, followed by the local support tuple (w,z,h,a,0,0). A limit row records cap plus one and carries no negative conclusion. The early stages restart from the root during extensions. Use one complete row per rank.

| File | Program | Cap per root | Use |
|---|---|---:|---|
| stage1.tsv | search.cpp | 6,000,000 | Original order, all roots |
| stage2.tsv | v2.cpp | 33,000,000 | Original order, selected extensions |
| deep.tsv | v2.cpp | unlimited | 576, original order |
| positive1.tsv | score.cpp | 36,000,000 | 432, all 22 positive roots |
| positive2.tsv | score.cpp | 160,000,000 | 432, four extensions |
| positive3.tsv | score.cpp | unlimited | 432, remaining 14 |

The primary manifests are ordinary576.csv (159 roots) and positive432.csv (22 roots). The file ordinary432.csv is exploratory and never contributes an exclusion to the positive order. The program audit.py uses a square-root reconstruction of the missing clip, checks the class key against edge words and recovers the canonical ranks. Additional observations about short gaps in gap.md are not used for pruning.

## Checks for incorrect pruning

These additional checks use the production CPU features except for the scalar build.

~~~sh
python3 build.py --audit
python3 build.py --simd --audit
python3 control.py
python3 branch_audit.py
~~~

The instrumented builds reconstruct free sectors from the centroids of the six incident triangles and compare candidate masks with direct separating-axis and class tests. They inspect prefixes of up to 36 visited states per root. The positive control feeds the placement engine all orientations recovered from the cyclic length words of 13 unequal-area pieces. The nominal area parameter sets the depth to 13. Impossible span-97 padding templates exercise both production mask sizes. Only the 13 actual classes can fit. Both recovered layouts are checked by the independent polygon validator.

The last branch to finish for area 576 in the ordinary order was also split after the first and second tiles. The replay of the latter uses the internal index of the triangle for this build. The following commands must use the matching template order. The quick branch audit recovers the eligible template lists and verifies both archived totals. The two split commands repeat the searches.

~~~sh
python3 split.py v2 576 91 5 0 > repeat91.log
python3 split3.py v2 576 91 5 0 > repeat-third.log
~~~

The records in branches91.log and third91.log sum each child subtree and add its common parent once. The first count is 1,031,377,465. Its triangle child has 309,201,602 nodes. The pilot log used a limit and adds no exclusions.

## Previous searches

Run in search/previous/. The original code uses a different symmetry reduction, choosing minimum class ID at the board corners. The earlier search is needed for the other ten searched divisors at 48 and the other sides through 49. The nine-piece control does not explore every side-504 candidate.

~~~sh
python3 check.py
python3 root_audit.py
python3 split_audit.py
python3 control_check.py
g++ -O3 -std=c++17 -march=native control.cpp -o control
./control < input504.log
g++ -O3 -std=c++17 -march=native corners.cpp -o corners
./corners 49
./corners 48 0 512
./corners 40 0 320
~~~

Use ./corners SIDE 0 AREA to run one earlier case to completion. For the earlier side-40 area-320 split, append a group number 0 through 5 followed by 6 and set TRACE=1. The earlier primary traces are in logs/320. The secondary driver split.cpp uses groups 0 through 6 to repeat seven selected roots. The earlier checker reconciles both totals. The old runs that reached caps on areas 432 and 576 are retained as history. The replacement proof uses only the new conclusive records for those two cases.

## Typesetting

Regenerate the vector figures with python3 figure.py in proof/ and python3 diagram.py in search/ if needed (ReportLab required). From the archive root, run tectonic Honeycomb.tex and tectonic Perfect_side.tex with Lato installed. The supplied PDFs are ready to read. The README illustration can be regenerated with pdftocairo -svg proof/compare.pdf proof/compare.svg.

