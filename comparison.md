# Finite caps and comparison at the opening

We transfer the [wall bound](walls.md) to finite boxes and compare the ordinary Dobrushin law with the law in the [opening geometry](surface.md). Assume $H\ge L-2$ throughout. This includes ordinary cubes, and also the iterated limit of height followed by width.

## 1. How much surface can approach a cap?

Each wall $U$ has a projected bounding rectangle of diameter $O(s_U)$ containing all its bounded complementary components. In each such component the height change due to the wall is $h_i-h_0$ in the notation of [wall erasure](walls.md#3-erasing-a-wall). Define $g_U$ to equal $|h_i-h_0|$ there, and zero on $U$ and in its unbounded complement. Then
$$
 \|g_U\|_\infty\le C s_U,\qquad
 \sum_{x\in\mathbb Z^2}g_U(x)\le C L s_U. \tag{F1}
$$
The first bound follows from the connected encoding. To see the second, erase every other wall, keeping $U$ with its relative record. Its outside height is now zero. Choose any binary labeling realizing separation, with value 1 at the bottom, 0 at the top and the reference values $\mathbf1_{\{z<0\}}$ at omitted sites. Define
$$
 f(x)=\sum_z \left(\mathrm{label}(x,z)-\mathbf1_{\{z<0\}}\right).
$$
This is finitely supported in $Q_L$. Its absolute value agrees with $g_U$ off $U$. In each neighboring pair of columns the absolute difference is at most the number of horizontal closures between them. The mandatory ones are at only two levels, and if both columns are good the difference vanishes. Hence the total variation over neighboring pairs is at most $C k_U$, counting the mandatory contribution only at bad columns. Summing along rows from outside $Q_L$ yields $\sum_x |f(x)|\le C L k_U$, proving (F1).

The height of a good column in $A$ is the sum of the signed changes of its enclosing walls. Likewise the outside height $h_0$ of a wall is the sum of the changes of the walls enclosing it. This follows by successively erasing walls and tracking the translations until the flat surface is reached. If a column is itself in a wall, its height within that wall's record is measured from the outside height. More explicitly, erasing a wall contributes the same shift to any remaining wall in one of its bounded complementary components, including its collars. A remaining wall in the unbounded complement is unaffected.

Call a record large if $s_U\ge l=\lfloor H^{1/4}\rfloor$, taking $H$ large. All smaller records together contribute at most $C l^3$ in absolute changes above any one base site. Indeed any such contributor has a site within distance $C l$ of the given site, these walls are disjoint, and the individual bound is $Cl$. For a given list $\mathcal R$ of the large relative records, write $T=\sum_{U\in\mathcal R}s_U$ and put
$$
 D=\bigcup_{U\in\mathcal R} U\ \cup\
 \left\{x:\sum_{U\in\mathcal R}g_U(x)\ge H/4\right\}.
$$
By (F1), $|D|\le C T$. Every surface edge at absolute height at least $H/2$ has a projected endpoint in $D$, allowing an immaterial unit change for vertical edges. Indeed in a small wall all local heights differ from its outside height by at most $Cl$. Off the walls the surface is at the column height or on the fixed rim. Both $Cl^3$ and $Cl$ are $o(H)$. In particular the number $N_{\rm high}$ of such edges satisfies
$$
 N_{\rm high}\le C\left(T+\sum_{\substack{U\ {\rm small}\\U\cap D\ne\varnothing}}s_U\right).
 \tag{F2}
$$

## 2. Comparing the surface laws

A finite-box admissible $S$ extends to the uncapped cylinder by leaving all additional variable edges open. Conversely an uncapped $S$ using only edges allowed in the finite box is admissible there. Above and below the box the open regions are then connected separately to their respective frozen sides, so the separation and rank conditions agree.

For these common surfaces the list expansion in [the closed-edge description](surface.md#3-integrating-out-the-droplets) gives
$$
 |\Delta_H(S)-\Delta(S)|
 \le C e^{-cH}(L^2+k(S))+N_{\rm high}. \tag{F3}
$$
Indeed, the only missing lists have an edge beyond a cap. Such a list meeting $S_0$, or meeting an edge of $S$ at absolute height less than $H/2$, must have total size at least $c'H$ by square connectivity. The rooted estimate bounds their total contribution by the first term. Only $O(L^2)$ mandatory edges can be touched within range of the variable columns. For each high edge the rooted absolute sum can be taken below 1 at large $\beta$. A droplet's rank in this comparison is always $r_0$ on the full lattice. In particular no new weight has been assigned to a droplet when the caps change.

Let $\nu$ be the normalized uncapped joint law of $S$ and its marks. The finite surface law is the marginal of this law tilted by
$$
 B_H(S)=\mathbf1_{\{S\ {\rm allowed}\}}\exp(\Delta_H(S)-\Delta(S)),
$$
with value zero when disallowed. We claim
$$
 \mathbb E_\nu |B_H-1|=o(1)\qquad(L\to\infty,\ H\ge L-2). \tag{F4}
$$
The same conclusion holds when $H\to\infty$ at fixed $L$.

Here are the summation details. There are $O(L^2)$ possible anchor sites for a wall, with at most $C^s$ records of size $s$ through a site. Each footprint of a mark lies within bounded distance of the active horizontal section. For any specified list of large records with total size $T$, (W2) bounds the joint probability together with further specified small records of total size $u$ by $e^{-b(T+u)}$ for arbitrarily large fixed $b$ at sufficiently low temperature. Choose $t=C e^{-cH}$ as in (F3). On the event of exactly this large list, (F2)–(F3) bound $1+B_H$ by
$$
 2\exp(t L^2+C' T)
 \prod_{U\ {\rm small}}
 \exp\big((t+C'\mathbf1_{\{U\cap D\ne\varnothing\}})s_U\big)
$$
for a fixed $C'$. Expand each factor as one plus its increment, apply the joint bound to prescribed records, and sum over all possible small records, dropping incompatibilities. The expectation of this product with the list event is at most
$$
 e^{-bT}\exp\left(
 O(L^2)\sum_{s\ge1} C^s e^{-bs}(e^{ts}-1)
 + |D|\sum_{s\ge1} C^s e^{-bs} e^{(C'+t)s}\right)
 \le e^{-bT}\exp(O(tL^2)+O(T)).
$$
The constants in the final $O$ terms can be taken independent of $b$ once $b$ is sufficiently large. Summing over **nonempty** large lists, the expectation of $1+B_H$ on their union is at most
$$
 2e^{O(tL^2)}
 \left[\exp\left(O(L^2)\sum_{s\ge l} C^s e^{-bs/2}\right)-1\right]=o(1).
$$
When the large list is empty there are no high edges, hence $S$ is allowed. The error is then bounded by $\exp(t(L^2+\sum_U s_U))-1$. The same product expansion bounds its expectation on this event by $\exp(O(tL^2))-1=o(1)$. This proves (F4). The estimates use the exponential wall bound before any change of measure, including on the rare configurations reaching a cap.

Thus the finite surface law and the uncapped one have total variation distance $o(1)$. For estimates in the finite spin model, we may use the uncapped wall law with a single $o(1)$ error. More precisely couple the two surface marginals to agree except on that error event, retain the conditional marks of the uncapped law, and sample the finite droplets given the finite surface. Given any surface the probability of specified droplets is at most $(a q)^{\sum_C |C|}$ by deleting them from their hard-core gas. This bound holds uniformly on the successful coupling event.

## 3. Covering the deviations from the two reference colors

Consider the common interior of the two systems, in columns of $A$ away from the perimeter. The reference spin is 1 at $z\ge0$, 2 below. On the successful coupling event, every spin different from the reference is covered by one of the following boxes.

* For a wall take its projected bounding rectangle times the vertical interval of radius $C s_U$ about its actual outside height $h_0$.
* For a droplet $C$ take the coordinate box spanned by the endpoints of its edges.

To check the first assertion before adding droplets, a column away from the walls has just one closure at its own height. It is connected vertically to the corresponding fixed colors. The interval from the reference height to the column height is covered by the wall boxes of the enclosing walls. In fact one can erase enclosing walls from the inside out. The current height moves to the outside height of the next enclosing wall, with each interval contained in that wall's box. Equivalently, insert from the flat surface in reverse order. Disjoint separated connected wall sets containing a given column in their bounded complementary regions are nested, by the planar collar description. At a wall column, all vertical closures lie within $C s_U$ of the outside height by the relative encoding. Beyond that interval the straight vertical paths again assign the two colors, and enclosing intervals cover any remaining offset.

Adding droplets cannot change a forced color outside their boxes. For a direct argument, take any binary separation labeling for the final closed set. The part supported on a droplet has its zero-at-infinity labeling supported inside its coordinate box, since the exterior of that box is connected. The decomposition in [§2](surface.md#2-component-weights) shows that the binary label at an uncovered site is forced. An open component disconnected from both fixed colors could take either binary label, so that site is indeed connected to its reference color in the final edge configuration.

## 4. Agreement of the local spin laws

Draw independent spin configurations in two finite systems with the same orientation of the fixed colors, each either standard or with an opening. Suppose they share an unmodified cube about the origin of radius $r$ tending to infinity. Take the horizontal sizes to infinity with the cap condition above. Except for an $o(1)$ coupling error, a nearest-neighbor path of disagreements from a fixed window to the boundary of this cube would give a chain of distinct covering boxes in the two samples, starting at the window, successive boxes at lattice distance at most one. A wall box has size parameter $s_U$, a droplet box parameter $|C|$. The total parameter along the chain must be at least $c r$, since each diameter is at most a constant times its parameter.

For any specified chain of total parameter $s$, its probability on successful couplings is at most $e^{-b' s}$ for arbitrarily large prescribed $b'$ at sufficiently large $\beta$. Use (W2), the conditional droplet bound and independence of the two samples. Specifying an absolute wall height only restricts the relative-record event further. Distinct wall boxes in one sample must come from distinct records at their given base positions.

The number of possible chains of total parameter $s$ is at most $C_{\rm window}C^s$. Choose the ordered sizes by a composition, each type and sample, and then the anchored shapes by the exponential counts. The first three-dimensional anchor, including the outside height for a wall, lies within a constant times the first size of the fixed window. For successive sizes $s_i,s_{i+1}$ there are at most $C(s_i+s_{i+1})^3$ choices for the relative anchor, absorbed in the exponential count. Thus the probability of a disagreement path tends to zero.

Finally, on the event with no such path, swap the two spins at every site of each disagreement component meeting the fixed window, using components within the common cube. No swapped site is on its boundary. This involution preserves the product weight, because every edge leaving a swapped component ends at an agreement site and both samples have identical interactions there. It exchanges the window restrictions, so the two marginal laws in the window have total variation distance at most the probability of the excluded path event. This proves local agreement, including for different sizes and either of the two geometries.
