# Closed edges and a single separating component

Write $Q_L=[-L,L]^2\cap\mathbb Z^2$. A column is indexed by $x\in\mathbb Z^2$, and the vertical edge in that column joining levels $h-1,h$ is said to have height $h$. The seam is the set of all height-zero vertical edges. We use $a=(e^\beta-1)^{-1}$ and keep $q$ fixed. Constants in exponents can be made as large as required by reducing $a$.

## 1. Two geometries

Start in a box of horizontal section $Q_L$, with the top and bottom at distances at least $H$ and at most $H+2$ from zero. Outside the box fix color 1 at heights $z\ge0$ and color 2 at $z<0$. The finite systems are as follows.

* **Standard.** All sites in the box are present. Put $A=Q_L$.
* **Opening.** Fix $R\ge2$ and $L\ge R+3$. Put $A=Q_R$. In columns of $A$ keep every site. In columns of $Q_L\setminus A$ omit the two levels $0,-1$, with the following exception. At a nearest neighbor of $A$ keep one of these two sites, level 0 if the sum of the two column coordinates is even and level $-1$ otherwise. Omitted sites have free boundary condition, hence no bonds to present spins.

These are induced subgraphs of the lattice. The alternating rim in the second construction prevents shifting the whole interface by one layer at zero cost. For fixed $R$, the second system as the distant boundary recedes is exactly the finite modification of $\mu_1^+\otimes\mu_2^-$ described in [the chamber construction](chambers.md). Indeed the added sites and all their incident bonds form a fixed finite set. Summing over the added spins gives a bounded strictly positive reweighting, and their conditional law depends only on finitely many old spins. The distant prescribed sides and caps give the stated half-space limits.

## 2. Component weights

Use the edge expansion from [the chambers](chambers.md). View the edge configuration on the whole lattice. Close every edge incident to an omitted site, and every edge with two frozen endpoints of different colors. Call this mandatory set $M$. Open all other edges between frozen sites. Every remaining edge is variable. All seam edges outside $A$ are mandatory. Under adjacency of edges lying on a common elementary square, $M$ is one connected set. The seam edges outside $A$ are connected since $\mathbb Z^2\setminus A$ is connected, and all edges incident to a hole join the seam component through the star of that hole.

Let $F$ be the set of closed edges. A configuration is admissible if no open path joins the two fixed colors. Up to constants its weight is
$$
 a^{|F\setminus M|} q^{r(F)},
$$
where $r(F)$ counts open components of present sites not connected to the frozen sites. Conditional on $F$, each such component receives an independent uniform color. Write $S$ for the square-connected component of $F$ containing $M$, and call the other components droplets.

Here are two useful facts.

1. $S$ alone separates the fixed colors.
2. $r(F)=r(S)+\sum_C r_0(C)$, summed over droplets. Here $r_0(C)$ counts the finite components of the full lattice with just $C$ deleted.

To prove them, temporarily regard omitted sites as isolated vertices. The ability to separate the two colors is equivalent to the existence of binary labels equal to 0 and 1 on the respective frozen regions and constant across open edges. Their gradient modulo two is supported on $F$. Restrict this gradient to any one square-component of $F$. It still sums to zero around every square because all closed edges of a square are in a single component. Hence it integrates to a labeling, since squares generate all finite lattice cycles. The gradient on a droplet integrates uniquely to a labeling zero near infinity, and it vanishes on the frozen vertices in the sense that their labels are zero. Indeed the frozen exterior is connected by edges outside that droplet. Removing these labelings modulo two leaves a witness on $S$. Conversely one may add arbitrary such droplet labelings to any witness on $S$, uniquely. Counting binary freedoms gives the second fact, with the same isolated-hole count on both sides. In particular $0\le r_0(C)\le |C|$.

Conversely, an admissible connected $S$ containing $M$ can be combined with any family of mutually non-touching droplets not touching $S$. Here touching means sharing an edge or having edges in a common square, and each droplet is a finite nonempty square-connected set of variable edges.

For the flat choice $S_0$, take $M$ plus the seam over $A$. Every admissible $S$ closes at least one vertical edge in each column of $A$. Let
$$
 k(S)=|S\setminus M|-|A|.
$$
This is the sum of the extra vertical counts (beyond one per column in $A$, and beyond the mandatory edges elsewhere) and all variable horizontal edges in $S$. We have $r(S_0)=0$ and $r(S)\le k(S)$. Indeed vertical runs alone have at most this many free components. The mandatory vertical closures at each exterior hole column form a consecutive interval isolating only omitted sites.

## 3. Integrating out the droplets

The droplet partition function $\Xi(S)$ is a hard-core gas with activities $w(C)=a^{|C|}q^{r_0(C)}$, forbidding touching. Thus the relative weight of $S$ compared to $S_0$ is
$$
 W(S)=a^{k(S)} q^{r(S)}\exp\Delta(S),\qquad
 \Delta(S)=\log\Xi(S)-\log\Xi(S_0). \tag{S1}
$$

We give details of the small-activity estimate we need. For a finite gas with each droplet incompatible also with itself, the log partition function has the expansion over lists of $m\ge1$ droplets, with coefficient
$$
 \frac1{m!}\prod_{i=1}^m w(C_i)
 \sum_{G\ \mathrm{connected}}(-1)^{|E(G)|}.
$$
The sum runs over connected spanning subgraphs of the incompatibility graph on the list positions. Formally this follows by expanding the product of compatibility indicators and decomposing the resulting graphs into connected components. The absolute signed sum is at most the number of spanning trees. Indeed, order the edges and apply the increasing greedy spanning-tree algorithm. For each fixed output tree, the allowed graphs consist of that tree plus any subset of the non-tree edges later than all edges on their tree path. Their signed sum has modulus at most one.

Let $s=\sum_i |C_i|$. For any fixed $b>0$, the sum of absolute coefficients times $e^{bs}$ over lists having an edge in a specified bounded neighborhood of a fixed lattice edge is uniformly small as $a\downarrow0$. To see this, there are at most $D^l$ connected edge sets of size $l$ through an edge, by traversing a spanning tree in the square adjacency graph of bounded degree. Thus for small $a$
$$
 \sum_{C'\ {\rm touching}\ C}|w(C')|e^{(b+1)|C'|}\le |C|.
$$
Root a spanning tree at a list position meeting the specified neighborhood. The sum of rooted tree weights with root polymer $C$, including the exponential factor and the factorial for the other labeled vertices, is at most $|w(C)|e^{(b+1)|C|}$. In fact, truncating tree depth, the recursion multiplies $|w(C)|e^{b|C|}$ by the exponential of the sum of the previous child bounds over touching polymers. The exponential follows by partitioning the labels into unordered child subtrees. Induction and then summing possible roots give the estimate. This absolute convergence, even with a small increase of all activities, justifies the formal expansion by exponentiation.

For each list use the footprint $P$ of all columns within maximum-norm distance one of any endpoint of an edge in the list. A contributing footprint is connected under maximum-norm steps of one and $|P|\le D s$. Whether the list touches $S$ is determined within this footprint. Group the terms of (S1) according to $P$, writing $\Delta=\sum_P\delta_P$. Each contribution is the list coefficient times the difference of the two indicators of avoiding $S$ and $S_0$ respectively.

We shall use the same formula also for an **uncapped cylinder** of fixed horizontal section $Q_L$. Allow finite excess $S\setminus M$ anywhere vertically, with the same two exterior colors on the sides. In the opening geometry the holes stay at their indicated heights. Require $S$ to separate the colors, including the two ends of the cylinder, which are connected to the corresponding frozen region at sufficiently large positive and negative heights. All lists in $\Delta$ use finite sets of variable edges of this cylinder. Only the difference of log partition functions is used. It is absolutely convergent since a contributing list touches $S$ or $S_0$ within a bounded horizontal region and each has only finitely many edges there. The separation and rank definitions agree with those in sufficiently tall finite boxes for each fixed $S$. Normalizability of (S1) is established in the [wall estimates](walls.md).

A useful locality property holds without the caps. For any footprint wholly inside $A$, the contribution from avoiding $S$ is invariant under a common vertical translation of its local surface data. In this assertion differences are understood after summing over the vertical translates of each list, or equivalently by subtracting the unrestricted list contribution from each avoidance indicator. The latter subtraction replaces avoidance by minus the indicator of touching, which is absolutely summable for a fixed footprint. This follows because every vertical translate remains allowed inside $A$. In particular $\delta_P=0$ if $S$ there is just a flat seam at any one height. Where the footprint meets the sides or holes we will only use unchanged data or the actual reference $S_0$.
