# Image bounds for perpendicular binary lenses

**A noncollinear family for Physics Commons PC-90284**

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
18 December 2026 | partial result

## 1. The bounds

In the two-plane problem [PC-90284](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674), suppose each binary has equal masses within the pair. Take a common midpoint, the point source at that midpoint, and perpendicular binary axes. After translation and rotation the poles are $\pm a_0$ on plane one and $\pm i b_0$ on plane two. The two positive total reduced masses are $M,N$. Let $H=1-\beta\in(0,1)$.

**Theorem.** There are at most **29** nondegenerate physical images for this family. There are at most **25** if
$$
 \beta(M+N/H)\ge 2R^2 \quad\text{or}\quad
 \beta^2 MN \ge 4 H R^4/27,\qquad R^2=a_0^2+b_0^2/H . \tag{1}
$$
The second bound is attained. We do not claim sharpness of 29 for perpendicular binaries, or resolve the unrestricted 31 versus 33 question.

The origin, axes and off-axis decomposition is motivated by Besevic [1, §3], whose 29-image example has **parallel, collinear** binaries. Jung's sharp collinear bound [2, Theorem 9] and the all-source exclusion near a fixed lens in [3] have different hypotheses. Here we get a scalar equation in the difference of two signed component ratios. Too many off-axis images would force a crossing with a nonpositive derivative. The corresponding physical coordinates and the axis counts impose conflicting inequalities.

## 2. Coupled coordinates and axes

Let $R^2=a_0^2+b_0^2/H$, $l=\sqrt H$, and set
$$
 Z=z/R,\qquad V=y/(lR),\quad
 A=a_0^2/R^2,\quad C=b_0^2/(HR^2),\quad
 m=\beta M/R^2,\quad n=\beta N/(HR^2).
$$
Thus $A+C=1$. Using $y=z-\beta\overline{P(z)}$ and $y-Hz=\beta\overline{S(y)}$ from [3], the equations are
$$
 Z-lV=\frac{m\bar Z}{\bar Z^2-A},\qquad
 V-lZ=\frac{n\bar V}{\bar V^2+C}. \tag{2}
$$


Every count excludes poles. Solving the first equation uniquely for $V$ leaves a nonzero constant multiple of the lens residual. By block elimination, nonsingularity of the four-real-variable system is equivalent to the requested real Jacobian condition. Exchanging $Z,V$ and multiplying both by $i$ exchanges $(A,m)$ with $(C,n)$. Thus assume $n\ge m$.

There is just the origin if either variable vanishes. Real and imaginary axes correspond in the two planes, by either equation. For real nonzero $Z$, let $a=lV/Z$. Then
$$
 Z^2=A+\frac m{1-a}>0,\qquad n=(1-H/a)(C+a^2 Z^2/H).
$$
None of $a=0,1,H$ is possible. Clearing gives a quartic with nonzero leading coefficient, so at most four pairs. Positive $a$ must lie in $(H,1)$ or $(1+m/A,\infty)$. In each interval the expression for $n$ is strictly increasing: $1-H/a$ increases and so do $Z^2$ and $a^2$. Thus more than two pairs require $a=-t<0$, giving
$$
 n=(1+H/t)\left(C+\frac{t^2}H\left(A+\frac m{1+t}\right)\right)
 > C+HC/t+At\ \ge\ C+2\sqrt{HAC}. \tag{3}
$$
On the imaginary axis apply the exchange above: more than two pairs require $m>A+2\sqrt{HAC}$.


## 3. Four images per scalar root at most

Off both axes write $X=(\Re Z)^2$, $Y=(\Im Z)^2$, $U=X+Y$, $W=|Z^2-A|^2$. Put
$$
 a=l\Re V/\Re Z,\quad b=l\Im V/\Im Z,\quad
 s=a+b,\quad d=a-b,\quad p=ab .
$$
By (2), $a=1-m(U-A)/W$, $b=1-m(U+A)/W$, so $d=2mA/W>0$. Neither ratio vanishes since the second equation would then force the matching component of $Z$ to vanish. In that equation the corresponding ratios are $H/a,H/b$, with difference $-2nC/|V^2+C|^2<0$. Hence $p>0$ and $s\ne0$. From $W=(U+A)^2-4AX$,
$$
 U=A(2-s)/d,\quad
 Xd^2=A(1-b)^2-md/2,\quad Yd^2=md/2-A(1-a)^2. \tag{4}
$$
In particular the signs of the two components of $Z$ are the only remaining choices at fixed $s,d$.

Set $c=A+HC,\ D=HA+C$. Computing $|V|^2$ in both ways gives
$$
 H|V|^2=a^2 X+b^2Y
 =\frac{A(s-2p)}{d}-\frac{ms}{2}
 =\frac{C(2p-Hs)}d .
$$
For the last equality use the sum formula for $U$ in (4) with $A$ replaced by $-C$ and ratios $H/a,H/b$. Applying the weighted sum formula also in reverse gives
$$
 \frac{md}{2}=c-\frac{2p}s,\qquad
 \frac{nd}{2}=\frac{Dp}H-\frac{2p}s . \tag{5}
$$
Explicitly, $|Z|^2$ times $H$ is $(-C)(Hs/p-2H^2/p)/(-Hd/p)-nHs/(2p)$. This yields the second identity using $A+C=1$.

Consequently
$$
 p=p_0+g d,\qquad p_0=Hc/D>0,\qquad g=H(n-m)/(2D)\ge0 ,
 \qquad s=\pm\sqrt{d^2+4p}. \tag{6}
$$
The two possible equations on $d>0$ are
$$
 f_\pm(d)=\frac{md}2\ \pm\ \frac{2p}{\sqrt{d^2+4p}}=c , \tag{7}
$$
where the sign is the sign of $s$. Squaring gives a polynomial
$$
 (c-md/2)^2(d^2+4p)-4p^2
$$
of degree four. Each positive root selects exactly one sign. The minus sign has exactly one root: in $m/2=c/d+2(p/d)/\sqrt{d^2+4p}$ the right side decreases strictly from infinity to zero. The plus sign starts below $c$ since
$$
 cD-H=AC(1-H)^2>0
$$
and tends to infinity. In particular if there are four physical off-axis quartets, there are three distinct plus roots, all physical. At one of them $f_+'\le0$ (otherwise all crossings are strictly upwards). No generic simplicity assumption is needed.


## 4. The obstruction at a crossing

At a plus root put $r=d/s\in(0,1)$, $k=1-r^2$, $u=2p/s=ks/2$ and $v=2H/s$. These are dimensionless variables. By (5),
$$
 c/u=1+mr/k,\qquad D/v=1+nr/k,\qquad uv=Hk . \tag{8}
$$
Differentiating (7), using $gd=p-p_0$, gives
$$
 d f_+'= c-\frac{(p+p_0)(s^2+d^2)}{s^3}
 = c\left[1-\frac{1+r^2}{2}
  \left(\frac{k}{k+mr}+\frac{k}{k+nr}\right)\right].
$$
Thus $f_+'\le0$ implies
$$
 m+n+\frac{2mn r}{k^2}\ \le\ 2r . \tag{9}
$$
If $m+n\ge2$ this is impossible. Also for $w_*=\sqrt{mn}$, (9) implies $w_*+r w_*^2/k^2\le r$, hence $w_*\le rk\le 2/(3\sqrt3)$ (substitute $rk$ for equality in the quadratic). So if $m+n\ge2$ or $mn>4/27$, every plus root has positive derivative and there is only one. With the minus root this gives $1+2(4+4)+4(2)=25$ as an upper bound. This extends to $mn=4/27$ for nondegenerate images by perturbing both masses upwards: any finite collection of distinct regular images persists. This proves the upper bound in (1).

For the general assertion suppose there are more than 29 nondegenerate images. Sections 2–3 imply four off-axis quartets and more than two pairs on **each** axis. In particular both strict mass inequalities from (3) hold. Take a physical plus root satisfying (9). Write
$$
 B=AC,\qquad z_*=\frac{mn}{B},\qquad L=\frac{B(1-H)^2}{H}.
$$
Then $m+n>1$, so $r>1/2$. By (9) and by multiplying (8),
$$
 mn< j(r):=\frac{(2r-1)k^2}{2r},\qquad
 L=r(m+n)-r^2+\frac{mn r^2}{k}
 \ \le\ r^2-\frac{mn r^2(1+r^2)}{k^2}. \tag{10}
$$
By the two strict axis bounds,
$$
 z_*>1+2\sqrt{H/B}>1+\frac{2}{\sqrt{L+4B}} . \tag{11}
$$


We need both coordinates in (4) positive. Put $P=u/k,\ Q=v/k$. Then $P=s/2<1$ by (4), and $Q=Hs/(2p)<1$ by $|V|^2>0$. Both are positive. Substituting (5) into (4), using $a=u/(1-r)$ and $b=u/(1+r)$, gives
$$
 \frac{1-r}{1+r} A(1-P)< C(1-Q)
      <\frac{1+r}{1-r} A(1-P). \tag{12}
$$
For instance $Xd^2=C(u-H)-A b^2(2/s-1)$, and $Yd^2=A a^2(2/s-1)-C(u-H)$. Also
$$
 P(k+mr)=A+HC,\quad Q(k+nr)=C+HA,\quad H=kPQ
$$
by (8), hence
$$
 P=\frac{A}{Ak+mr+Ck(1-Q)},\qquad
 Q=\frac{C}{Ck+nr+Ak(1-P)} .
$$


Since $m>A,\ n>C$, both $P,Q$ are less than $1/(k+r)$. Thus (12) gives $A/C>h$ and $C/A>h$ with
$$
 h=\frac{r(1-r)^2}{(1+r)(1+r-r^2)},\qquad
 B\ge B_*(r):=\frac{h}{(1+h)^2}. \tag{13}
$$
Here the product bound follows from $A+C=1$.

It remains to check just the following rational inequalities:
$$
\begin{array}{ll}
 [1/2,2/3]: & j/B_*<12/5,\\
 {}[2/3,1): & j/B_*<4,\quad
 (12/5)r^2(1+r^2)>4k^2,\\
 & r^2+B_*\big(4-3r^2(1+r^2)/k^2\big)<4/9 .
\end{array} \tag{14}
$$
Indeed $L+4B<2$ by (10), so (11) gives $z_*>1+\sqrt2>12/5$, while $z_*<j/B_*$. This excludes the first interval. On the second, (10) gives
$$
 L+4B\le r^2+B\big(4-z_*r^2(1+r^2)/k^2\big)<1 .
$$
Thus $z_*>3$. Substituting this stronger bound and using (13) in the negative term gives $L+4B<4/9$ by (14), so $z_*>4$, again a contradiction.

**Arithmetic for (14).** Write each inequality as a positive difference, left minus right for the third and right minus left for the others, in reading order. On $[a,b]$ put $r=(a+bt)/(1+t)$ for $t\ge0$. Clearing positive denominators gives the following coefficient lists, descending, up to positive factors:

1. $3832,71652,294426,535059,497988,233280,43740$.
2. $972,5670,12663,13491,6897,1363$.
3. $486,1458,1467,528,31$.
4. $3402,20736,53703,77076,66393,34373,9916,1232$.

The first inequality also holds at the right endpoint by equal numerator and denominator degrees and positive leading coefficients. The second only needs finite $t$. This finishes the general bound.

## 5. Attainment in the range (1)

Take $A=C=1/2$, $m=n=2$ and let $l$ decrease to zero in (2). At zero the equations decouple. For a real-axis binary $Z=m\bar Z/(\bar Z^2-A)$ with $m>A$, the origin, $\pm\sqrt{A+m}$ and $\pm i\sqrt{m-A}$ are five regular zeros. Indeed the absolute derivative of the antiholomorphic right side there is respectively $m/A$, $(2A+m)/m$ and $|2A-m|/m$, none equal to one. The other binary is a rotation. All 25 pairs persist by the real implicit function theorem at small positive $l$. In original units take $R=1$, $a_0^2=A,\ b_0^2=HC,\ M=m/\beta,\ N=Hn/\beta$. These are admissible at each such $l$, and the distinct pairs give distinct first coordinates by (2). This proves attainment, without treating the decoupled endpoint itself as physical.

**Optional finite check.** In the same normalized family take $R^2=2$ so the poles are $\pm1,\pm i l$ and the total masses are $4/\beta,4l^2/\beta$. The separate script audit.py uses $z=h-t+it$ in the original equation and eliminates $t$ between real and imaginary parts after clearing denominators. For $l=1/10,1/2,2/3$ it finds respectively 25, 25 and 17 real roots of a squarefree degree-33 resultant. See [3, projection criterion] for the simple-root correspondence: the leading coefficients in $t$ are nonzero constants, so a simple real projected root has one simple lift, real by conjugation. Neither type of pole can solve the cleared system (at a first pole the first-plane numerator survives, and at a second the second-plane numerator survives). This check is independent of (4)–(14) and not needed in the proof.

## References

1. I. Besevic, [A Negative Answer to Perry's Multiplane Gravitational Lensing Product Question](https://hexagonmath.org/pdf/2611.01508v2), Theorem 1.1 and §3.
2. H. C. Jung, [Thirty-One Certified Real Images and the Collinear Ordering Atlas for the Two-Plane (2,2) Gravitational Lens](https://doi.org/10.5281/zenodo.25340120), Theorem 9 and §5 item 1.
3. [Physics Commons proposal #2674](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674), statement and earlier all-source exclusion near a fixed lens. The proof above does not need a general complex intersection count.

