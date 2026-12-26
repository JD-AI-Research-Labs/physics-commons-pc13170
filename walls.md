# Walls of the uncapped cylinder

Use the notation of [the closed-edge description](surface.md). We establish an exponential estimate for connected changes to the flat seam. The constants in the final exponent can be made arbitrarily large by increasing $\beta$ at fixed $q$. All estimates are uniform in the radii.

## 1. Good columns and the rim

At a column $x$ let $d_x$ count the extra vertical edges of $S$ there, as in the definition of $k(S)$, plus the number of incident variable horizontal edges in $S$. Thus $\sum d_x\le2k(S)$. Call $x$ bad if $d_x>0$ or if $x$ lies on the inner perimeter of $A$ and has a single vertical closure at a nonzero height. Write
$$
 b_x=d_x+\mathbf1_{\{x\ {\rm bad}\}} .
$$
A good column in $A$ has one closure at a height $h_x$ and a good column outside $A$ has only the mandatory vertical closures. Give the latter height 0. Nearest-neighbor good columns have equal heights. For two columns in $A$ this follows from separation of the two ends and all horizontal bonds between the columns being open. At the perimeter it holds by definition.

Every bad column of zero $d_x$ has a column with positive $d$ within maximum-norm distance one. For the standard box even a single neighboring exterior column forces height zero if no extra closure intervenes. For the opening, consider a straight side through $x$ and a neighboring perimeter site $y$ on the same side, using the inward direction along the side at an endpoint. Their two outward neighbors have complementary omissions. If all four columns have zero $d$, the two inside heights agree, whereas each outward neighbor with one hole permits only two consecutive inside heights. A missing level 0 permits 0 or 1, and a missing level $-1$ permits $-1$ or 0, by the open horizontal bonds at every other level. This forces zero. Consequently $\sum b_x\le C k(S)$ and the same bound holds within any component of the bad set under maximum-norm adjacency, using the excess contributed there. Both endpoints of a variable horizontal closure belong to the same component.

## 2. Positive marks for the droplet interaction

For arbitrarily large $B$, taking $\beta$ sufficiently large, the estimate in [§3](surface.md#3-integrating-out-the-droplets) gives
$$
 |\delta_P(S)|\le e^{-B|P|}\sum_{x\in P} b_x=:t_P .
$$
Indeed, the footprint is nearest-neighbor connected, being the union of one-step neighborhoods of a square-connected collection. If it contains only good columns, all heights there agree, and the difference vanishes by vertical translation or exact agreement with the reference near the rim. Otherwise there are at most $C|P|+C\sum_{x\in P}d_x$ edges of either surface to touch in these columns. Apply the rooted estimate there, using $|P|\le D s$ for lists of total size $s$, and absorb the polynomial factor by increasing the initial exponent.

Expand the positive weight in (S1) as
$$
 W(S)= a^{k(S)} q^{r(S)} e^{-\sum_P t_P}
 \prod_P \left(1+[\exp(\delta_P+t_P)-1]\right). \tag{W1}
$$
Call the selected footprints marks. Each hits a bad site. The footprint index set is fixed independently of the surface, using all possible lists before the avoidance test. The expansion has nonnegative terms and finitely many possible footprints for fixed horizontal section. In particular it defines a joint weight on the surface and marks. A **wall** $U$ is a connected component, under maximum-norm steps of one, of the union of bad columns and all marked footprints. Let $k_U$ be the excess in this component, and put
$$
 s_U=k_U+\sum_{P\ {\rm marked\ in}\ U}|P|.
$$
Then $|U|\le C s_U$. There is no excess outside the walls. The compensation $\sum_P t_P$ is a sum of nonnegative one-column terms proportional to $b_x$.

## 3. Erasing a wall

We spell out the geometry used to erase an entire wall at once. In the base lattice use nearest-neighbor steps for the complementary components $D_0,D_1,\ldots$ of $U$, with $D_0$ unbounded. The collar in each $D_i$ consists of the sites there at maximum-norm distance one from $U$. It is nearest-neighbor connected. One proof is to thicken each unit cell centered in $U$ to a closed square of half-side $1/2+\epsilon$, $0<\epsilon<1/4$. The union is connected with connected interior and has disjoint simple polygonal boundary curves, since even diagonal neighbors overlap in their interiors and no sides merely touch. Complement components correspond to the nearest-neighbor components of cells outside $U$. Adjacent outside cell centers can be joined directly, and a curve in the open complement, perturbed to avoid grid corners, traverses nearest-neighbor cells. Each remaining portion of an outside cell connects to its center, by moving coordinates toward the center. Each complement component has one boundary curve by planar separation. This curve traverses the cells of the collar, passing through no grid corner. It meets every such cell in its interior since the thickening enters the cell and misses its center. This proves the asserted connectivity.

Every collar consists of good columns, hence has a common height $h_i$. A bounded component containing an exterior or perimeter column has $h_i=0$. Follow an outward base path from that column until hitting $U$, staying outside $A$ after leaving its perimeter. The last column before the hit is a collar site of height zero. Also $h_0=0$ if $U$ contains a perimeter or exterior column, by looking after the last hit along such a path to infinity.

Erase the marks in $U$. Restore the flat pattern on $U$ at height $h_0$, using the mandatory edges as usual if the wall meets the rim or exterior. In each bounded $D_i$ shift the whole remaining configuration vertically by $h_0-h_i$. A nonzero shift occurs only in a region strictly inside $A$. Indeed, if $D_i$ contains an exterior or perimeter column then $U$ must also meet the perimeter or exterior, by following an outward path. Thus $h_i=h_0=0$ in that case. If the restored height is nonzero, the wall itself is strictly interior. These operations are on $S$ only, since droplets have already been summed.

The new configuration is admissible. In a good column the labels witnessing separation are forced above and below its closure, ignoring isolated holes. Shifting the labels together with the edges matches the restored flat labels across the collars. No variable horizontal closure joins the wall to its complement, since both endpoints would be bad. The open bonds across the restored joins therefore respect the labels. To check square-connectivity, the flat vertical edges on $U$ together with the collar seam edges form a connected set, since adding the one-step collars connects even diagonal steps by nearest-neighbor paths. Mandatory edges there attach through the hole stars. Each part of the old surface away from this band connects to the collar before it can enter $U$, because successive edges on a square have projections at most one step apart, and no variable horizontal closure is incident to a good collar site. Thus all remaining pieces still attach. More explicitly, a square touching $U$ has all its columns in the band, and a closed edge projecting across the edge of a collar can only be horizontal there if it is mandatory. Such mandatory edges are connected to the reference seam.

The binary freedoms counted by $r(S)$ factor over the walls. In good columns the labels are prescribed apart from omitted vertices, and all constraints on free labels within a wall involve only the wall and its collars. The number of freedoms lost in erasing $U$ lies between zero and $k_U$, by the vertical-run bound. Other walls retain all their freedoms. Every remaining marked footprint lies in one $D_i$ and its contribution in (W1) is unchanged by the common translation there, by the locality in [§3](surface.md#3-integrating-out-the-droplets). The compensation terms lost in erasure are nonnegative in the sum $\sum_P t_P$.

## 4. Encoding and the probability bound

A wall of size $s=s_U$ through a specified base site has at most $C^s$ possible descriptions, using heights relative to $h_0$. Here are details accounting for vertical locations.

* The connected set $U$ has size at most $Cs$, so its shape takes at most exponentially many choices. Marked footprints inside it with total size at most $s$ likewise take at most exponentially many choices. Indeed $\prod_{P\subset U}(1+e^{-b|P|})\le e^{C|U|}$ for large $b$ when the product runs over connected footprints, by the connected-set count.
* Keep the edges of $S$ with a projected endpoint in $U$ or its collars. There are $O(s)$ such edges by the vertical counts and bounded number of mandatory edges per column. They are connected in an edge graph of fixed finite range, for example joining edges with endpoints at maximum-norm distance at most four. To see this, compress excursions of square-adjacent paths of $S$ outside the kept set. An excursion lies in a single $D_i$, since a square missing the band stays in one nearest-neighbor component, and a square touching $U$ is contained in the band. Its two attachment edges meet the same collar. Those collar edges are connected in the finite-range graph by the common height on a connected collar, with the extra mandatory edges within bounded distance of the seam. This proves the claim. Use the seam edge at a specified unbounded-collar site as anchor, shifted to height zero. The bounded-degree walk count gives at most $C^s$ shapes. In particular the height span in this description is at most $Cs$.
* This record determines the changes to the collar heights and all replaced edges. The restored outer height is read from the unbounded collar in the erased configuration. Thus erasure with the record is injective, including the inverse shifts in the holes.

For a prescribed wall record, the weight ratio before and after erasure is at most
$$
 (a q)^{k_U}\prod_{P\ {\rm marked\ in}\ U}(e^{2t_P}-1).
$$
For any desired $b>0$, choose $B$ much larger in §2. Multiplying the product by $e^{b\sum |P|}$ bounds it by
$$
 \prod_{P\ {\rm marked\ in}\ U} \exp(2e^{b|P|} t_P)
 \le \exp(C k_U),
$$
using $e^v(e^u-1)\le e^{u e^v}-1$ for $u,v\ge0$, the connected-footprint count, and $\sum_{x\in U} b_x\le C k_U$. The constant in the final exponent can be bounded independently of $b$ by taking $B-b$ large. Thus for any prescribed $b$ and sufficiently small $a$, the ratio is at most $e^{-b s_U}$.

Erase any finite list of specified walls successively, retaining their relative records. The other walls keep their projected positions and relative data, since each is wholly in one complementary component. For clarity, two distinct walls cannot straddle two different nearest-neighbor components of the complement of the other, because an entire one-step neighborhood separates them. If a collar of a remaining wall is also in the erased wall's collar, its height changes by exactly the same translation as the rest of that remaining wall. No additional bad sites or marks are created. Thus the product of the preceding bounds applies to the joint occurrence.

Erasing all walls leaves $S_0$ with no marks, of weight one. The total joint mass is finite for fixed horizontal section, by summing $C^s e^{-bs}$ over possible records through each of the finitely many allowed base sites and taking the product of one plus these sums. Normalizing, we have proved
$$
 \Pr\{\text{specified wall records occur}\}\le
 \exp\left(-b\sum_U s_U\right). \tag{W2}
$$
The estimate sums over all unprescribed walls. We use both (W2) and the exponential count of relative records in [the comparison argument](comparison.md).
