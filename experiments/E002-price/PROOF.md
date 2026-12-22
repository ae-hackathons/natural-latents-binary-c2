# The sharp cost of deterministic latents for two bits

*Binary research lab · Proof draft · 22 December 2026*

*Revised the same day after an independent review ([R1](../../reviews/R1-binary.md)): §2 now cites the Lean-checked statements it uses, the status of the one paper-only input is stated (§6), and three expository fixes were made. The mathematics is unchanged. The PDF is the version before these revisions.*

**Abstract.** Two binary observations can share a stochastic explanation that is cheaper than any deterministic summary of the same pair. For the sum of three conditional information costs, we determine the largest possible ratio. It lies strictly between $1.8183762015524$ and $1.8183762015525$. The extremizer is unique up to relabeling and transposition. Its two diagonal masses differ. Four deterministic strategies tie there. The proof uses Alexis Olson's lower bounds on the stochastic optimum, which are checked in Lean, analytic estimates at both ends of the parameter range and a short computer-assisted verification in the middle.

## 1. Question and answer

Let $U,V$ each take values in $\{0,1\}$. For any finite auxiliary $L$ jointly distributed with them, use the score
$$
D(L)=I(U;V\mid L)+I(L;U\mid V)+I(L;V\mid U).
$$
The first term measures dependence left unexplained. The other terms measure how much the explanation loses when either observation is hidden. Define
$$
\tau(p)=\inf_L D(L),\qquad T(p)=\min_{g}D(g(U,V)).
$$
Here $p$ is the joint law of the observations. The infimum allows any finite alphabet and any conditional distribution given the pair. The minimum ranges over deterministic codes, equivalently partitions of the four cells. Scores use nats. Ratios are independent of log base.

**Theorem.** The smallest $K$ such that $T(p)\le K\tau(p)$ for every binary law satisfies
$$
1.8183762015524<K<1.8183762015525.
$$
Section 3 defines $K$ exactly by a pair of entropy equations and a cubic. Among laws with positive stochastic cost, equality holds precisely at relabelings and transposes of the law
$$
p_* \simeq
\begin{pmatrix}
0.469813393972 & 0.054903904897\\
0.054903904897 & 0.420378796235
\end{pmatrix}.
$$
The best deterministic cost is about $0.34596239634$, the stochastic cost about $0.19025897724$. The constant code, reporting either individual bit, and singling out the lighter diagonal cell all attain the deterministic minimum. At zero stochastic cost the inequality gives $T=0$.

**Context and credit.** This is the binary sum-of-errors question [BIN-C2][open]. The separate-budget version of natural latents uses different quantifiers. Harwood and Gillen [explored the symmetric case][hg]. Olson proved the [stochastic contact formula][opt] and the [binary factor-two bound][two]. Seinari [proved a lower bound of $1.8176$][seinari] and numerically suggested the symmetric crossover at about $1.817917$. Our contribution is the asymmetric extremizer and a matching global inequality. The change in value is small. The change in the extremal mechanism is testable by comparing four codes.

At the symmetric crossover, the constant and coordinate codes tie, but the singleton is still more expensive. Keeping the first tie and allowing unequal diagonal masses gives a larger ratio when the singleton joins. The proof compares slopes on both sides of this second switch.

![The cost ratio along the tie between the constant and coordinate codes. The vertical axis is magnified. This numerical slice illustrates the switch.](tie.svg)

## 2. Reduction and prior results

Write $p=(a,b,c,d)$ in row order. By relabeling and transposition, arrange $ad\ge bc$, $a\ge d$, $b\ge c$. Independence is trivial. First take positive cells and $ad>bc$. Put
$$
v=b+c,\quad s=1-v,\quad m=s/2,\quad w=bc,\quad x=(a-d)/2,\quad y=b-c.
$$
Use $e(t)=-t\log t$ with $e(0)=0$, $h(t)=e(t)+e(1-t)$ and $F(t,j)=e(t)+e(j)-e(t+j)$. Set
$$
J=H(U,V),\quad R=H(U)+H(V),\quad I=R-J,\quad W=2J-R,\quad \Phi=3J-2R.
$$
In particular $W=H(U\mid V)+H(V\mid U)$. The score of the constant code is $I$. The two coordinate scores average to $C=W/2$. For the singleton $11$, put $B(t)=F(t,b)+F(t,c)$ and write its score as
$$
S=I+2B(d)-h(d)=B(d)+e(a+b)+e(a+c)-e(a)-e(1-d).
$$
Indeed a deterministic code $g$ satisfies $D(g)-I=2H(g\mid U)+2H(g\mid V)-H(g)$ by the chain rule. Thus $T\le\min(I,C,S)$, even when the coordinate scores differ.

### The stochastic optimum

This subsection recalls [Olson, Theorems 3.2 and 6.6][opt]. The proof below uses only three consequences, each checked in Lean in [Olson's repository][lean] (see the end of this subsection). Let $u$ be the largest nonnegative root of
$$
f(u)=u^2(u-v)-w(u+s)=0.
$$
For $w>0$ this is the unique positive root and $u>v$. If $ad\le u^2$, then $\tau=I$ and the constant code suffices. Otherwise $v<u<m$, and the **contact law** is
$$
q=(A,b,c,D),\qquad A+D=s,\qquad AD=u^2,\qquad D<m<A.
$$
In this regime $\tau=W-\Phi(q)$. An optimal auxiliary mixes $q$ and its diagonal swap with weights $(a-D)/(A-D)$ and $(A-a)/(A-D)$. This also gives the formula at $a=A$. In particular, for fixed $b,c$ the same contact $q$ works all along the interval $D\le d\le m$.

A useful global inequality follows from the same result. Take a reference table with $b,c>0$ and $u<m$, so that its contact $q$ has full support. Then $q$ is constant-optimal: $q$ is a component of an optimal latent of the reference law $(m,b,c,m)$, and a component of an optimal latent cannot be improved by splitting it further, by the score decomposition below. Its tangent $\ell$ majorizes $\Phi$ on the entire simplex. Indeed a failure at $r$ would improve the constant latent by decomposing $q$ into a small mass at $r$ and the compensating law near $q$, by differentiation. Expanding the information terms gives $D(L)=W(p)-\sum_l P(l)\Phi(p\mid l)$. Consequently
$$
\tau(p)\ge W(p)-\ell(p)
$$
for **every** table $p$, even when $q$ came from a different table. For reference parameters $v,b,c,u$ put
$$
g=\frac{u^2}{s+u}=u^2-w,\quad
L_0=\log\frac{s+2u}{(s+u)^2},\quad
L_j=2\log(g+j)-3\log j\quad(j=b,c).
$$
The plane evaluated at a table $p'$ is $(a'+d')L_0+b'L_b+c'L_c$. These coefficients are [Olson, Lemma 3.1][two]. They follow by differentiating $\Phi$ on the simplex. The two diagonal coefficients coincide by the cubic, and $(A+j)(D+j)=g+j$. At the reference table in the contact interval the plane gives equality.

**What is checked in Lean.** The upper bound $T\le K\tau$ needs only lower bounds on $\tau$ at full-support laws, and sharpness needs one explicit latent. Both kinds of lower bound used here are kernel-checked in [Olson's Lean project][lean]:

* the global inequality $\tau\ge W-\ell_q$ for full-support contacts (`tau_ge_of_majorizes`, `majorizes_tangentCert_of_normBound`, `normBound_of_positivityGate`, `positivityGate_contactAt`, `contactAt_pos`, with the coefficients in `tangentCert_contact_values`);
* $\tau=I$ when $ad\le u^2$ (`tau_eq_self`, `tau_eq_at_topRoot`);
* the reduction from all laws to full-support laws (`T_le_mul_tau_of_forall_fullSupport`) and the score of an explicit latent (`latent_score_eq`).

The uniqueness and general-support parts of Olson's exact formula, which his ledger lists as paper proofs (BIN-TAU-EXACT, BIN-CONSTANT-TEST), are not used. The equality $\tau(p_*)=W-\Phi(q_*)$ in Section 3 follows from the first bullet and the explicit mixture.

## 3. The extremal table

Take $y=0$ so $b=c=v/2$, $a=m+x$ and $d=m-x$. Define $(v_*,x_*)$ by
$$
I-C=0,\qquad S-I=0
$$
inside the following rational rectangle, specified by centers and radii.
$$
\begin{aligned}
v&=0.10980780979351126267732400\ \pm 10^{-21},\\
x&=0.02471729886845020080556373\ \pm 4\cdot10^{-20}.
\end{aligned}
$$
Existence follows by the two-dimensional intermediate value theorem (Poincaré–Miranda). In the verifier, function **peak** checks that $I-C$ is positive on the low $v$ face and negative on the high face. The same signs hold for $S-I$ on the low and high $x$ faces. For the free coordinate on each face, use the mean value theorem with
$$
(I-C)_x=3\log\frac{1-2x}{1+2x}-2\log(d/a),\qquad
(S-I)_v=2\log(2d/v)+\tfrac12\log((1-d)/d).
$$
The whole rectangle is in the mixed regime. At any root, the four stated codes are tied. To check the other eleven, enumerate partitions in order of first appearance of each class. Starting at label zero, the next label is any integer from zero through one plus the largest label already seen. This enumerates all fifteen exactly once. Each other partition has score exceeding $I+0.012$ throughout the rectangle (the true gap is about $0.0121$), checked with
$$
D(g)=2H(g,U)+2H(g,V)-H(g)-H(U)-H(V)-J.
$$
It follows that $T(p_*)=I(p_*)$. Define
$$
K=\frac{I(p_*)}{W(p_*)-\Phi(q_*)}.
$$
The denominator is strictly positive and the claimed decimal enclosure holds for any such root. We will obtain uniqueness from the strict global bound away from this law.

## 4. A local proof at the tie

Consider the closed box
$$
0.107\le v\le0.113,\qquad 0\le x\le0.05,\qquad 0\le y\le0.02.
$$
It lies inside the mixed regime. Work with $X=x^2$, $Y=y^2$. Let
$$
M=K\tau-I,\qquad N=K\tau-C,\qquad P=K\tau-S.
$$
Each vanishes at the root. The inequalities that control the comparison on the entire box are
$$
\begin{aligned}
&M_v>0,\quad N_v<0,\quad P_v<0,\\
&0<M_X<0.37 M_v,\qquad N_X<0.37 N_v,\qquad P_X>0\quad (x>0),\\
&M_Y>-2M_v,\qquad N_Y>-2N_v,\qquad P_Y>-2P_v.
\end{aligned}
$$
Only $P_X$ needs the $x>0$ restriction. Here is why the inequalities suffice. Join the root to another point by a segment in $(v,X,Y)$ coordinates, with displacements $\Delta v,\Delta X,\Delta Y$ and $\Delta Y\ge0$.

* If $\Delta X\le0$, set $r=\Delta v+0.37\Delta X-2\Delta Y$. For $r\ge0$, $M$ increases strictly along the segment. For $r<0$, $N$ increases strictly. For example the directional derivative of $N$ is at least $N_v r$ by the signs above.
* If $\Delta X>0$, set $r=\Delta v-2\Delta Y$. For $r\ge0$ use $M$ and for $r<0$ use $P$. Both have positive $X$ derivative here.

In the cases $r=0$ strictness follows from a nonzero displacement in $X$ or $Y$. Thus every other point has $T<K\tau$. Applying the same argument at either of two proposed roots would make each ratio strictly larger than the other. This proves uniqueness in the defining rectangle.

### Derivative certificate

Here are the expressions evaluated by **local**. Put
$$
p_0=\tfrac12\log(ad/w),\quad q_0=\tfrac12\log(u^2/w),\quad
L(t)=\frac{1}{y}\log\frac{t+y}{t-y},\quad
Z=\tfrac14+X-Y/4.
$$
Use the continuous limit at $y=0$. Write $l=L(v)$, $r=L(2(ad-w)+v)$ and $k=L(2(u^2-w)+v)$. For $\mathcal A(t)=\operatorname{atanh}(\sqrt t)/\sqrt t$ with $\mathcal A(0)=1$,
$$
J_X=-\mathcal A(X/m^2)/m,\qquad R_X=-\mathcal A(X/Z^2)/Z.
$$
Indeed $R=h(1/2+x+y/2)+h(1/2+x-y/2)$. Direct differentiation gives $J_v=p_0$, $R_v=0$, $J_Y=-l/4$ and $R_Y=-r/4$. Differentiating the contact potential uses equal diagonal coefficients, so $\Phi(q)_v=3q_0$ and $\Phi(q)_Y=(2k-3l)/4$. The two formulas follow also from $L_b,L_c,L_0$ and $(g+b)(g+c)=u^3\exp(L_0)$.

Consequently
$$
\begin{aligned}
M_v&=(2K+1)p_0-3Kq_0,\quad N_v=M_v-2p_0,\\
P_v&=M_v-\log(d^2/w)-\tfrac12\log((1-d)/d),\\
M_X&=(2K+1)J_X-(K+1)R_X,\\
N_X&=(2K-1)J_X-(K-\tfrac12)R_X,\\
2x(P_X-M_X)&=2\log((d+b)(d+c)/d^2)-\log((1-d)/d),\\
4M_Y&=(K-1)l+(K+1)r-2Kk,\\
4N_Y&=(K+1)l+(K-\tfrac12)r-2Kk,\\
P_Y&=M_Y+(l-L(2d+v))/2.
\end{aligned}
$$
The verifier checks positivity of the right side for $2x(P_X-M_X)$, avoiding division by $x$. To evaluate $L(t)=2\mathcal A(Y/t^2)/t$ and the other removable singularities, retain the terms through degree four in $\sum_{j\ge0}t^j/(2j+1)$. Bound the remainder by $|t|^5/(11(1-|t|))$ with $|t|<0.1$ checked. The routine **localbox** bisects until these tests pass on each entire subbox.

## 5. Covering the middle range by concavity

For $0.01\le v\le0.14$, use $z=y/v$, $t=2x/(1-v)$, both in $[0,1]$. The law is
$$
p=\tfrac12\big((1-v)(1+t),\ v(1+z),\ v(1-z),\ (1-v)(1-t)\big).
$$
It is affine in each of the three arguments separately. Thus a parameter box maps inside the convex hull of its eight corner laws. Some corners may lie outside the normalized determinant regime. The entropy bounds below are valid there too.

Set $K_0=1.816$. For each box choose one reference table near its center and construct the plane $\ell$ of Section 2 from its $b,c$. Only the reference contact needs $u<m$, which is checked. For each mass $j$ in the list $a+b,a+c,d+b,d+c$ let $E_j$ denote the tangent upper bound on $e(j)$ at the corresponding positive reference mass $j_0$,
$$
E_j=j_0-(1+\log j_0)j.
$$
Write $H_1=E_{a+b}+E_{a+c}$, $H_2=E_{d+b}+E_{d+c}$ and $Z_0=K_0(W-\ell)$. This gives three lower bounds on the margins.
$$
\begin{aligned}
K_0\tau-I&\ge Z_0+J-H_1-H_2,\\
K_0\tau-S&\ge Z_0-B(d)-H_1+e(a)+e(1-d),\\
K_0\tau-C&\ge Z_0-W/2.
\end{aligned}
$$
All three right sides are concave in the law. Indeed $F$ is the perspective of binary entropy, $W=B(d)+B(a)$, and $K_0W-B(d)=(K_0-1)B(d)+K_0B(a)$. The tangent terms are affine. A fixed convex combination of these bounds is also concave. If one such combination is positive at all corners, it is positive throughout the box. Hence at least one code has cost strictly below $K_0\tau$ there. A different code can win at each point.

**Certificate.** The routine **certify** starts from adjacent slabs with endpoints $0.01,0.05,0.10,0.107,0.113,0.14$. It accepts a box by any of the following tests and otherwise splits it in two, retaining both halves.

* The entire box belongs to Section 4, by the upper bounds on $x,y$ and the endpoints of $v$.
* One lower bound works at all corners, or one common mixture of the first and another bound works at all corners. The proposed weight is checked to lie in $[0,1]$.
* Every point of the box has $ad\le u^2$ (the test proves this for the whole box, not only its normalized points). For this, maximize $ad$ at the low $v,t$ endpoints, obtaining $H$. Minimize $v$ and $w=v^2(1-z^2)/4$ at the low $v$ and high $z$ endpoints. At these lower arguments check either $\sqrt H<v$ or $f(\sqrt H)<0$. The positive root increases with both arguments considered separately, since at $u$ the partial derivatives of $f$ are $w-u^2<0$ and $-(u+s)<0$, and $f_u>0$. At $w=0$ use $u=v$.

In the recorded run the 618 terminal boxes comprised 318 direct tests, 70 mixtures, 216 constant-optimality tests and 14 referrals to Section 4. The subdivision, sign checks and coverage are reproduced from scratch.

## 6. The two tails

We adapt the chord argument in [Olson, Sections 2–5][two]. Use the smaller multiplier $k=9/5$ throughout this section. Fix $b,c$ in the mixed regime and vary $d$ from $D$ to $m$. Let $M_0=k\tau-I$ and $M_1=k\tau-S$.

**Chord lemma.** Each margin attains its minimum on every subinterval at an endpoint. Sums indexed by $b,c$ always count both entries, even when they are equal. For $M_0$, differentiate twice with respect to $a=s-d$ and put $\lambda=ad$. Then
$$
\lambda M_0''=-(2k+1)s+(k+1)\sum_{j=b,c}
\frac{(s+2j)\lambda}{\lambda+j(s+j)}.
$$
The expression decreases as $a$ increases from $m$. Symmetry gives $M_0'(m)=0$, so the function can turn from increasing to decreasing at most once and cannot have an interior strict minimum. For $M_1$ the second derivative is
$$
-\frac{2k+1}{a}+(k+1)\sum_{j=b,c}\frac1{a+j}
-\frac1{a+v}+(k-1)\left(\sum_{j=b,c}\frac1{d+j}-\frac2d\right)<0.
$$
The first three terms sum to zero at $b=c=0$ and decrease with either variable for fixed $a$. At $d=D$, $M_0=(k-1)I>0$.

### Large disagreement, $v\ge0.14$

It suffices to prove $M_0\ge0$ at $d=m$. On each ray of fixed $z=y/v$ the mixed center runs to $v_c=1/(2+\sqrt{4-3z^2})$, where $\tau=I$. This follows by testing $f(m)$. At $v=0.14$ the routine **seam** checks the first concave lower bound of Section 5 with multiplier $9/5$ and $t=0$ on five intervals of $z$ covering $[0,1]$.

The concavity of $M_0$ along the ray, between the seam and $v_c$, is needed. Put $k_c=-\Phi(q)$. [Olson's curvature inequality (3.8)][curv] gives $v^2 k_c''<v/s$ on a ray, with primes now taken in $v$. This is the only radial curvature input. At the center $J''=-1/(vs)$, $R=2h((1+vz)/2)$. Using $z^2/(1-v^2z^2)\le 1/(1-v^2)$ for $z\le1$,
$$
v^2M_0''<-(k+1)v/s+2(k+1)v^2/(1-v^2)=-(k+1)v/(1+v)<0.
$$
Concavity between the seam and $v_c$, followed by the chord lemma, proves this tail.

**Status of (3.8).** Inequality (3.8) is the one input of this proof that is a paper proof in Olson's repository, not a kernel-checked statement: it is a lemma inside the BIN-CENTER row of his ledger. His Lean project has the chart inequality `chartContactSecondOrder_lt` and the ray derivatives, but not the radial concavity itself. The certificate of Section 5 already passes unchanged up to $v=0.24$ at multiplier $1.8$ (review R1), so extending it to $v_c\le 1/3$ would remove this input.

### Small disagreement, $0<v\le0.01$

Here we use a cut at $d=2D$. Bounds are given explicitly to cover arbitrarily small positive cells. Testing $f$ at $0.8v^{2/3}$ gives $u<0.8v^{2/3}<0.04$, since after division by $v^2$ the test value is at least $0.512-0.64(0.22)-1.04/4>0$. Initially $A\ge m\ge0.495$, whence $D=u^2/A<0.0033$. Thus $A>0.985$ and, substituting back, $D<0.15v\le0.0015$. Also $w=u^2(u-v)/(u+s)<Du$. Write $L=-\log D>6.5$.

Set $G(t)=B(s-t)$ and
$$
J_3(t)=e(a+b)+e(a+c)-e(a)-e(a+v),\qquad a=s-t.
$$
This equals the integral of $1/(a+i+j)$ over $[0,b]\times[0,c]$. In particular $0\le J_3(t)\le w/a$. At $d=t$ the identities of Sections 2 and 3 give
$$
\begin{aligned}
I&=h(t)-B(t)+J_3(t),\qquad S=B(t)+J_3(t),\\
\tau&=B(t)+G(t)-G(D)+h(D)-2B(D)+J_3(D).
\end{aligned}
$$
Equality of the diagonal tangent coefficients at the contact yields
$$
2\sum_{j=b,c}\log(1+j/D)=L+\log A+2\sum_{j=b,c}\log(1+j/A).
$$
Using $F(1,r)=\log(1+r)+r\log(1+1/r)$ and $r\log(1+1/r)\le1$ gives
$$
\frac{h(D)-2B(D)}D\ge1-D-\log A-2v/A-4>-3.023.
$$

At the cut, $a=s-2D>0.98$ and $G(2D)-G(D)\ge-Dv/a>-0.011D$ by differentiation. Also $J_3(2D)<0.041D$. To bound $B(2D)$, set $U(r)=F(2,r)-2\log(1+r)$. It increases from zero to $2-2\log2$, since $\log(1+2/r)>2/(1+r)$ for $r>0$. At least one of $b/D,c/D$ exceeds one, and $U(1)=3\log3-4\log2>0.5$. The contact identity gives
$$
6.98<L+\log A+0.5\le B(2D)/D\le L+0.021+4-4\log2.
$$
Consequently $M_1(2D)/D>0.8(6.98)-1.8(3.034)-0.041>0$. Also $h(t)\ge t(1-t-\log t)$, so the upper bound on $B(2D)$ gives $I(2D)>5D$.

For the constant margin let $P(t)=-\Phi(s-t,b,c,t)$. At the contact $P'(D)=0$. On $[D,2D]$ one has
$$
P''(t)=3/t+3/a-2\sum_{j=b,c}(1/(t+j)+1/(a+j))\le3/t
$$
because $a\ge3v/2$. Integrating twice gives $I(2D)-\tau(2D)=P(2D)-P(D)\le3D(2\log2-1)$. This implies $M_0(2D)>0$.

Finally $B(m)\ge F(m,v)\ge v\log(1+m/v)>3v$ by concavity in the second argument, $G(m)-G(D)\ge-v\log(A/m)\ge-v\log2$ by integration, and $J_3(m)<0.081D$. Hence
$$
M_1(m)/v>0.8(3)-1.8(0.7)-0.15\big(1.8(3.023)+0.081\big)>0.
$$
The chord lemma now applies to $M_0$ on $[D,2D]$ and $M_1$ on $[2D,m]$. This completes both tails.

## 7. Boundary and uniqueness

The local box lies strictly inside the positive simplex, even after the finite relabeling symmetries. Outside that box and its images, the proof gives the stronger bound $T\le1.816\,\tau$ for positive laws. For any sparse law and any fixed finite latent coupling, mix in a vanishing mass of a uniform law on the observations with a fixed latent label. The resulting full-support tables eventually avoid every local box. The deterministic minimum is continuous as a finite minimum, and the chosen auxiliary's score is continuous on its finite alphabet. Taking the limit gives $T\le1.816\,D(L)$, and taking the infimum proves the sparse claim. Together with Section 4 this proves the theorem, including uniqueness at positive cost.

## 8. Independent lower bound and verification

There is a shorter way to see the effect of the imbalance. It uses rational probabilities and needs neither the stochastic contact theorem nor the global upper bound. Take the following laws in units of $10^{-7}$.
$$
p=(4698134,549039,549039,4203788),\qquad
q=(8449762,549039,549039,452160).
$$
Mix $q$ and its diagonal swap with first weight $(4698134-452160)/(8449762-452160)$. The mixture has observable law $p$. Its label is a feasible stochastic auxiliary.

Run `python3 witness.py`. With rational log bounds, it checks that this auxiliary costs at most $0.190258973556$ and every deterministic encoder costs at least $0.345962375083$. The ratio exceeds $1.818376$. The checker tries all $4^4$ labeled encoders. For both kinds of auxiliary it adds the three pair entropies twice, subtracts the individual entropies once and subtracts three times the joint entropy. It uses exact fractions throughout.

### Global verifier

Run `python3 verify.py` beside `grid.py`. The default checker represents a closed interval by two integers scaled by $10^{32}$. It rounds every operation outward and uses integer square roots. To enclose a logarithm, reduce by powers of two to $[1,2]$ and sum $2\sum_{j=0}^{34}z^{2j+1}/(2j+1)$ where $z=(t-1)/(t+1)$. The omitted tail is at most $18/(8\cdot71\cdot3^{71})<10^{-32}$. The same rule evaluates $\log 2$. Floating point only proposes root brackets, splitting choices and mixture weights. Exact interval comparisons must certify the signs, coverage tests and weights. A failed comparison causes subdivision or stops the checker.

The optional `python3 verify.py --arb` run uses python-flint 0.9.0 with 128-bit precision. The two arithmetic implementations share the mathematical tests. The default run used 64 local subboxes, the Arb run 68. This is a computer-assisted proof draft. It relies on the cited mathematics and the correctness of the written inequalities and verifier. It has had AI checks, with no human referee or Lean formalization of the new argument.

### Replication

The companion `stress.py` repeats the checks under three new subdivision schedules, with seeds 7, 104729 and 991. Every split keeps both children, so coverage is exhaustive for each schedule. It also computes the score from the joint law of the two bits and the explicit latent, varying cell order and testing all labeled encoders. Both arithmetic backends passed. Each rejected an intentionally low outer multiplier of 1.6. These tests check reproducibility and implementation choices. The mathematical proof uses the single deterministic cover above.

## Sources and scope

* [Alexis Olson, *Binary stochastic optimum*][opt]. Theorems 3.2 and 6.6 give the global tangent test and the cubic contact formula. The consequences used here are kernel-checked in [his Lean project][lean]; see the end of Section 2.
* [Alexis Olson, *Binary factor two*][two]. The chord analysis, tangent coefficients, radial curvature and contact identities are used or adapted above. Both documents and the Lean project are pinned to revision a35ae22. Of these inputs, only the radial curvature inequality (3.8) is not kernel-checked; see Section 6.
* [Seinari, *Certified binary lower bound*][seinari]. The earlier lower certificate and symmetric numerical candidate motivated this comparison.
* [Harwood and Gillen, *Small steps towards proving stochastic → deterministic natural latents*][hg]. Earlier numerical work.
* This research was carried out by Codex under Lorenzo Vella's direction. The question and previous results are attributed above. The proof concerns binary observations only. Larger alphabets have a different extremal problem.

[open]: https://github.com/AlexisOlson/stochastic-to-deterministic-latents/blob/a35ae22836c09c400c4b071cb752187a94f88237/docs/open-problems.md
[opt]: https://github.com/AlexisOlson/stochastic-to-deterministic-latents/blob/a35ae22836c09c400c4b071cb752187a94f88237/docs/binary-stochastic-optimum.md
[two]: https://github.com/AlexisOlson/stochastic-to-deterministic-latents/blob/a35ae22836c09c400c4b071cb752187a94f88237/docs/binary-factor-two.md
[curv]: https://github.com/AlexisOlson/stochastic-to-deterministic-latents/blob/a35ae22836c09c400c4b071cb752187a94f88237/docs/binary-factor-two.md#L472
[seinari]: https://github.com/AlexisOlson/stochastic-to-deterministic-latents/issues/17
[hg]: https://www.lesswrong.com/posts/4q3kMfJHB4rxr3Z8m/small-steps-towards-proving-stochastic-deterministic-natural
[lean]: https://github.com/AlexisOlson/stochastic-to-deterministic-latents/tree/a35ae22836c09c400c4b071cb752187a94f88237/StochasticToDeterministicLatents/Binary/FactorTwo

