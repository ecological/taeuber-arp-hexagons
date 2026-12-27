# Perfect hexagon partitions at every count from 73 onward

## Claim and attribution

**Theorem.** For every integer \(N\ge73\), some regular hexagon on the triangular lattice has a partition into \(N\) convex polyiamonds of equal area, no two congruent even after reflection. The construction below gives \(N-2\) parallelograms and two pentagons except at \(N=75\), where the separate certificate uses four pentagons.

This is a computer-assisted proof for review. The four-region geometry, alternating cuts, use of a 24-rectangle seed and the coprime case are due to CazzoKenny, [Study 07](https://github.com/cazzokenny/Sophie-Taeuber-Arp-Problem/blob/952d5c1/research/papers/07.pdf), especially §§2–5. The 75-piece case uses [Study 03](https://github.com/cazzokenny/Sophie-Taeuber-Arp-Problem/blob/952d5c1/research/papers/03.pdf). The seed is [solution24.csv](https://github.com/platers/mondrian-problem/blob/9d2c7c6/perfect/solution24.csv) from platers and contributors. The argument below extends the four-region construction to the other residue classes. Its main addition is an arithmetic bound that separates the lengths in one clipped region from those in the two rectangular regions, including when parity alone fails. No priority claim is made here. No result about assembling three separate perfect squares is needed.

## 1. Geometry and finite cases

Use lattice basis vectors at \(60^\circ\), with coordinates \(x,y\) and \(z=x+y\). Use ordinary area in these coordinates. The unit hexagon
\[
 \max(|x|,|y|,|z|)\le1
\]
has area 3. Write \(N=3m+r\) with \(r\in\{1,2,3\}\), so \(m=\lfloor(N-1)/3\rfloor\). Except at 75, put
\[
 A=3/N,\quad c=r/N,\quad W=1-c=mA,\quad S=1+c,
 \quad\delta=c^2/2,\quad \lambda=\delta/A.
\]
Let \(p=1\) for \(r=1,2\) and \(p=2\) for \(r=3\), and put
\[
 t=(pA+\delta)/S,\quad B=S-t,\quad \ell=m+r-p.
\]
For \(m\ge24\) direct substitution gives \(0<c<t<1\) and \(c<B<1\). A box \(P(w,h,d)\) means \(0\le X\le w,\ 0\le Y\le h,\ X+Y\le w+h-d\). Its area is \(wh-d^2/2\), where \(0\le d<\min(w,h)\). Use the following local lattice isometries.

| Region | Box | Image \((x,y)\) | Area divided by \(A\) |
|---|---|---|---|
| \(U\) | \(P(1,W,0)\) | \((X+Y+c-1,1-X)\) | \(m\) |
| \(V\) | \(P(1,W,0)\) | \((Y+c,X-1)\) | \(m\) |
| \(C\) | \(P(S,t,c)\) | \((c-X,X+Y-t)\) | \(p\) |
| \(E\) | \(P(S,B,c)\) | \((X-1,B-X-Y)\) | \(\ell\) |

Indeed \(U\) and \(V\) are respectively the parts with \(y\ge0,z\ge c\) and \(y\le0,x\ge c\). The remaining part has \(x,z\le c\) and splits at \(z=c-t\) into \(C\) above and \(E\) below. These inequalities give the four boxes by substitution. The column of areas follows from the box formula.

A horizontal strip uses the whole bottom edge of the current box and a vertical strip the whole left edge. Each strip has area \(A\). Alternate the two directions, leaving the clipped corner at the upper right. Start horizontally in \(U\), vertically in \(V\), and in \(E\) start horizontally for \(r=1\) and vertically otherwise. Leave the final piece of \(E\) intact. In \(C\), take one vertical strip if \(p=2\) and leave the final piece intact. In \(U,V\) stop at weight 24 and stretch the same unit-square rectangle tiling into the remainder. Put the first template coordinate along the edge that would have been used for the next strip, exchanging the template axes in the specified exceptional cases.

The checker verifies that the seed has 24 disjoint interiors, total area one, individual areas \(1/24\), and distinct widths \(a_i\) and heights \(b_i\). All resulting pieces have lattice directions and rational coordinates. Multiplication by a common denominator produces the required integer partition. Parallelograms with area \(A\) and side lengths \(x,A/x\) have the same shape up to congruence exactly when their shorter sides agree, since their angles are fixed up to supplement.

For \(73\le N\le1536\), transpose the seed in \(U\) for
\[
 76,77,78,80,99,108,135,385,528,770,1155
\]
and in \(V\) for \(76,77,78\). For \(N=75\) instead use \(A=1/25,\ c=1/50,\ p=1\), recomputing \(W,S,t,B\). Give \(U,V\) each a clip of side \(1/5\), so each now has weight 24. Take their alternating strips down to a single clipped piece, without using the seed. The two omitted corners together form the rhombus \(4/5\le x,z\le1\) of area \(1/25\). Keep \(C\) intact and start \(E\), of weight 25, vertically. For all 1,464 finite counts the checker verifies every strip clearance, all final weights, distinct parallelogram shapes and distinct longest sides for the pentagons. A box clipped by positive \(d<\min(w,h)\) is a pentagon with longest side \(\max(w,h)\).

## 2. Comparing the strip lengths

For the rest of the proof \(m\ge512\). There are no transpositions. At weight \(j\), let the length to be used for the cut be \(L_j\). Subtracting the strip thickness and switching direction gives \(L_{j-1}L_j=(j-1)A+d^2/2\). We first use this as a formal recurrence, then check clearance.

Define \(u_{m+1}=u_m=1,\ u_i u_{i+1}=i/m\) for \(1\le i\le m\) and \(v_i=Wu_i\). The two lengths in \(U,V\) are \(u_i,v_i\) in alternating order, and the strip indices are \(25\le i\le m\). We have \(u_{i+2}/u_i=(i+1)/i\). For \(\rho_i=u_i/u_{i+1}\), the identities
\[
 \rho_m=1,\quad \rho_{m-1}=1-1/m,\quad
 \rho_{i-2}/\rho_i=1-1/(i-1)^2
\]
show strict increase of \(u_i\) up to \(m\). Since \(\rho_i=i/((i+1)\rho_{i+1})\), for \(2\le i\le m\)
\[
 \frac{i^2}{m(i+1)}\le u_i^2\le\frac{i}{m}.
\]

Write \(g_j\) for the corresponding length in \(E\) and \(Q_i=iA+\delta\). Let \(s=m\) if \(r=1\), otherwise \(s=m+2\). Start the recurrence with \(g_s=S,\ g_{j-1}g_j=Q_{j-1}\). When \(s=m+2\) this starts one index before the first cut, giving \(g_{m+1}=B\) as required. Actual strips have \(2\le j\le\ell\). For \(2\le j\le m\) put \(T_j=g_j/u_j,\ f_j=1+\lambda/j\). Then
\[
 T_{j-2}/T_j=f_{j-2}/f_{j-1}.
\]
The accumulated factor descending from the top \(a\) of one parity to \(j\) lies between 1 and \(f_j/f_a\), by inserting the intervening ratios to telescope. When \(r=1\) the two starting values are \(S\) and \(Wf_{m-1}/S\). When \(r=2,3\) they are \(Wf_m/B\) and \(Bf_{m-1}/f_m\), and direct substitution gives \(W<B<1\). Therefore
\[
 1-1/m<g_j/u_j<1+1/m \qquad (2\le j\le\ell).
\]
Indeed in the first case a lower bound is \(W/S\) and an upper bound is \(S f_2\), with \(c=1/N,\lambda=1/(6N)\). In the other cases the bounds are \(W,f_2\), with \(\lambda\le1/(2m)\), including the extra \(B\) at index \(m+1\).

All actual strip lengths in the three sequences exceed \(\sqrt A\), by the lower bound on \(u_i\) and \((1-1/m)^2(4/3)>1\). Also \(g_2<1/4\), and \(c\le A<g_1=Q_1/g_2<(1+\lambda)\sqrt A<1/4\). The residual dimensions in \(E\) are consecutive recurrence lengths, and both initial dimensions exceed \(c\), so no strip touches the clip. The last pentagon in \(E\) has longest side below \(1/4\). In \(C\) the longest side is \(S\) for \(r=1,2\). For \(r=3\) the single extra strip uses length \(t\), and its other side is
\[
 z_* = A/t=(2m+4)/(4m+5)\in(1/2,3/5).
\]
The residual dimensions are \(S-z_*>2/5\) and \(t>c\), so this pentagon is also valid and distinct.

In particular all strip comparisons in the three main sequences are comparisons of long sides. Any two such lengths whose indices differ by at least six are distinct. Indeed \(u_{i+6}/u_i\) is the product of three factors \(1+1/k\) with \(k=i,i+2,i+4\le m\), so it exceeds \((1+1/m)/(1-1/m)\). The bounds just proved apply to \(u,v,g\) alike.

## 3. The rectangular arms and the template

Write \(\nu\) for the exponent of 2 in a nonzero rational. From the two-step recurrence, descending by two increases \(\nu(u_i)\) by at least one at even indices and decreases it by at least one at odd indices. At the top the values of \(u\) are 1 and \((m-1)/m\). In particular at \(i\le m\) one has
\[
 \nu(u_i)\ge (m-i)/2\ \text{for even }i,\qquad
 \nu(u_i)\le -(m-i)/2\ \text{for odd }i.
\]
Here \(|\nu(W)|\le\log_2(4m)\le m/32\).

Both \(u\) and \(v\) are strictly increasing up to \(m\). Also \(W>i/(i+1)\) for \(i\le m-2\). Thus the only possible equality between the arms is \(u_i=v_{i+1}\) for \(i<m\). For even \(i\), \(\nu(u_i)>0\) and \(\nu(v_{i+1})\le0\) since the top odd-indexed \(v\) is \(3m/N\) or \(3(m-1)/N\) with odd numerator. For odd \(i\), equality would require \(m-i\le-\nu(W)\le m/32\) by the displayed bounds and integrality. If \(m\) is even, then \(\rho_i\le1-1/m<W\). If \(m\) is odd, the product formula for \(\rho_i\) gives
\[
 \rho_i\ge1-\frac{m-i}{2i^2}>1-\frac1{4m}\ge W
\]
in this short range. Thus the strips in the arms are all distinct.

The template side pairs, up to exchange of arms, are
\[
 (a_i u_{24},b_i v_{25}),\qquad (a_i v_{24},b_i u_{25}).
\]
The seed checks give \(a_i,b_i\le7/8\), \(|\nu(a_i)|,|\nu(b_i)|\le8\), and maximum ratio of a smaller to a larger width \(384/385\). Therefore first and second coordinates have opposite valuation signs and cannot be interchanged in a congruence. Within each copy the widths are distinct. Across copies an equality would require a width ratio \(W>384/385\). All template sides are at most \((7/8)u_{25}< W u_{25}\), excluding every arm strip.

When \(r=3\), the extra strip of long side \(z_*\) cannot match a template because \(u_{25}\le\sqrt{25/m}<1/2\). For indices \(i\ge m/2\), the lower bound on \(u_i\) gives \(v_i>3/5\). Below \(m/2\), both \(|\nu(u_i)|\) and \(|\nu(v_i)|\) exceed \(\log_2(5m)\), which bounds \(|\nu(z_*)|\). This excludes every arm strip.

## 4. A height bound for long products in the clipped region

For a positive rational \(x\), write \(H(x)\) for the larger of its reduced numerator and denominator. Then \(H(xy)\le H(x)H(y)\), \(H(1/x)=H(x)\), and \(H(x^2)=H(x)^2\). Let \(O(k!)\) denote the **odd part** of a factorial.

Fix an actual strip \(g_j\), let \(L=s-j,\ q=\lfloor L/2\rfloor\), and put
\[
 M=m^{q+3}/O(q!).
\]
For \(i\ge j-5,\ 1\le i\le m\), one has \(H(u_i)\le M\). Indeed \(u_i\) is the alternating product of \(k/m\) for \(i\le k<m\). Each side has at most \(\lceil(m-i)/2\rceil\) factors at most \(m\), counting the surviving factor \(m\) when the number of terms is odd. Both integer products are divisible by \(O(\lfloor(m-i)/2\rfloor!)\), since every consecutive run of \(a\) integers of step two has product divisible by the odd part of \(a!\), by counting multiples of odd prime powers. Now \(m-i\le L+5\le2q+6\). For shorter products the same bound follows because \(m^a/O(a!)\) is nondecreasing up to \(a=m\). More explicitly, when \(\lfloor(m-i)/2\rfloor<q\), use \(m^{a+1}/O(a!)\le m^{q+1}/O(q!)\) at \(a=\lfloor(m-i)/2\rfloor\). Consequently arm lengths in this range, even multiplied by any template factor, have height at most \(2^{25}mM\), since \(H(W)\le4m\) and the seed factors have height at most \(2^{23}\).

Write \(Q_i=P_i/D\) with primitive progression \(P_i=bi+a\), obtained by dividing \(6Ni+r^2\) and \(2N^2\) by \(\gcd(6N,r^2)\). Thus \(b\ge2m\), \(D\le32m^2\), and \(\gcd(a,b)=1\). Write \(R\) for the quotient of the products of alternate \(P_i\) over the \(L\) consecutive indices \(j,\ldots,s-1\), beginning in the numerator. The recurrence gives
\[
 g_j=S^{(-1)^L}D^{-(L\bmod 2)}R.
\]

**Cancellation bound.** The common divisor of the two products defining \(R\) is odd, since either all terms are odd or the even terms are on just one side. For any prime dividing a term, choose \(i_*\) with maximal valuation. The valuation of every other term is at most that of \(i-i_*\), since the prime is coprime to \(b\). The valuation of the common divisor is bounded by the sum over indices other than \(i_*\), hence by the valuation of \((i_*-j)!(s-1-i_*)!\), a divisor of \((L-1)!\). In particular
\[
 H(R)\ge \frac{\sqrt{\prod_{i=j}^{s-1} P_i}}{O(L!)}.
\]

We claim that for \(L\ge64\)
\[
 H(R)>2^{32}m^4 M,\qquad H(g_j)>2^{25}mM. \tag{1}
\]
The second follows from \(H(S)\le4m,\ H(D)\le32m^2\). For \(64\le L\le m/2\) each \(P_i\ge m^2\), and \(O(L!)/O(q!)\le L^{L-q}\). Thus
\[
 H(R)/M\ge (m/L)^{L/2}/m^3.
\]
The logarithm of \((m/L)^{L/2}\) is concave in \(L\), so it suffices to check both endpoints. Each of \((m/64)^{32}\) and \(2^{m/4}\) exceeds \(2^{32}m^7\) for \(m\ge512\), by checking at 512 and comparing growth rates.

For \(m/2\le L\le m\) use \(\prod P_i\ge(2m)^L L!\). Since \(\nu(L!)-\nu(q!)=q\) and \(\binom{2q}{q}\le4^q\),
\[
 H(R)/M\ge \frac{2^{L/2}}{m^3}\frac{2^q q!}{\sqrt{L!}}
 \ge\frac{2^{m/4}}{m^3\sqrt{L+1}}>2^{32}m^4.
\]
Here \(2^{m/4}>2^{32}m^8\) for \(m\ge512\). This proves (1).

It follows that \(g_j\) cannot equal an arm strip, since any such index \(i\) must satisfy \(i\ge j-5\). A collision with a template side requires \(j\le25\), since \(g_j>(1-1/m)u_j\) and the template sides are at most \((7/8)u_{25}\). Thus both 24 and 25 satisfy the required index bound. The height of \(z_*\) is at most \(5m\), so it too is excluded.

For distinct \(E\)-strips compare \(g_j\) with \(g_{j-d}\), \(d>0\). The index gap is at most five. Equal parity is impossible because \(g_{j-2}/g_j=Q_{j-2}/Q_{j-1}<1\). For odd \(d\), the product \(g_jg_{j-d}\) is an alternating quotient of \(d\) successive \(Q_i\)'s. Each has height at most \(32m^2\). Equality would give \(H(g_j)\le(32m^2)^{5/2}\), contradicting (1) since \(M\ge m^3\) and in fact \(M\ge m^4\) by \(q!\le m^{q-1}\) for \(q\ge1\).

## 5. Short products and reproducibility

It remains to consider \(L=0,\ldots,63\). Here \(j\ge m-63\), so \(g_j>(1-1/m)j/m>3/5\) when \(j\le m\), with the same conclusion for \(B\) at \(m+1\). This excludes the templates and \(z_*\). For the remaining comparisons, put \(m=512+X\). Using integer polynomial arithmetic, the checker forms the differences
\[
 g_j-g_{j-h}\quad(h=1,3,5),\qquad
 g_j-u_i,\ g_j-v_i\quad(j-5\le i\le j+5,\ i\le m).
\]
It clears denominators by the defining recurrences. Each denominator polynomial has nonnegative coefficients and positive constant term. Each numerator has nonzero constant term and all its nonzero coefficients have the same sign. Thus none can vanish for \(X\ge0\). These checks also include the harmless virtual index \(s=m+2\) and redundant comparisons \(u_{i-1}-v_i\) near the top. This completes the proof.

Run **python3 all_counts.py** with Python 3.9 or later, keeping **seed24.csv** next to it. The script verifies the seed, all 1,464 small cases and 4,853 shifted polynomial signs. It uses only the standard library. The geometric and height estimates for the infinite range are the mathematical part of the proof.
