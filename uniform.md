# A temperature bound independent of the height law

We prove a stronger version of [the joint mixture theorem](mixtures.md). For each $q\ge3$ there exists a finite $\beta_0(q)$ such that at every finite $\beta\ge\beta_0(q)$, **every** probability distribution on
$$
 \{P^a:1\le a\le q\}
 \ \cup\
 \{P^{ab}_t:a\ne b,\ t\in\mathbb Z\}
$$
gives a deterministically attainable mixture. There is no tail condition on the heights. The same restriction of the pinned palette applies.

Keep the chamber construction and [the geometry of the opening](heights.md#1-opening-and-target). We replace the surface and belt proof in heights §§2–4. In that proof the mandatory edges along missing sites act as a scaffold whose local vertical length grows with $m$. Here we use only bonds of the actual graph. The key distinction is between closed components capable of separating distant boundary parts and all other closed components. This gives bounds independent of $m$ as soon as $R\ge m+10$, which we can always arrange before taking either volume limit.

## 1. Active components of the closed set

Use horizontal size $L>R+10$ and first take finite caps at $\pm H$, $H>m+10$. Include a layer of frozen sites at the distant ends of **each piece**. More precisely the upper piece is $Q_{L+1}\times[m+2,H+1]$ with the outer horizontal perimeter and top frozen, and the lower one is defined correspondingly down to $-H-1$. Each sheet extends to the three distant sides of $Q_{L+1}$ with those sides frozen and its straight edge toward the opening free except for the actual contacts there. No frozen sites are added along missing parts of the perforation. This gives the ordinary spin law in heights §1 since every bond to the outer prescribed spins is present. Fix open the edges internal to each connected frozen part. We call these disjoint parts **terminals**. There are $m+4$ of them. Terminal colors are specified by the chosen height $h\in\{0,\ldots,m\}$ and two distinct colors, upper and lower.

Elementary squares present in this graph generate its finite cycles modulo two. Start with the intact vertical prism over $A=Q_R$, through the caps. Attach the upper and lower boxes, each with a connected intersection with the prism. For each sheet attach the strip of elementary squares joining the row $-R\le x\le R$ at $y=R$ or $-R$ to its neighboring sheet row, then the whole sheet rectangle. Again each intersection with what precedes is connected, and these pieces include every edge. The spaces of cycles of two graphs with connected intersection together generate that of the union, by closing excursions with paths in the intersection. Each rectangular piece has the square generation property.

For an edge set $C$ of variable bonds consider binary vertex labelings with gradient supported on $C$, modulo a global constant. Write $\mathcal L(C)$ for the space of these gradients and $\pi(C)$ for its image in the terminal label space modulo constants. All labels are constant on each terminal. Call a nonempty square-connected set $C$ **active** if $\pi(C)\ne0$, equivalently if deleting $C$ alone disconnects some pair of terminals. Here square adjacency always uses squares present in this graph.

For the closed set $F$, restriction of any gradient in $\mathcal L(F)$ to one square component still integrates, by the square generation just proved. Consequently the gradient space is the direct sum over components. The terminal images add as subspaces. In particular with $S$ the union of active components, the separation condition for the two prescribed colors depends only on $S$. The dimension $r(F)$ of the kernel of terminal restriction equals the number of open components missing the terminals. Thus
$$
 r(F)=r(S)+\sum_{C\ {\rm passive}}\dim\mathcal L(C),
 \qquad
 \dim\mathcal L(C)\le |C|.
 \tag{U1}
$$
Conversely any admissible union $S$ of active square components can be combined with any mutually non-touching family of passive components avoiding $S$.

Each active component contains at least $2R+1$ edges. Between any two terminals there are $2R+1$ edge-disjoint paths, one in each section with $x=-R,\ldots,R$. Use the central vertical column at $y=0$ in that section and connect to sheets by the straight runs at their own heights. The upper and lower terminals are met at the caps. Moreover, in any admissible $S$ at least one active component $C_*$ by itself separates the upper and lower terminals, by the addition of terminal images. It must hit the vertical in **each** column of $A$.

Use $S_0$ consisting of the verticals at height $h$ in $A$. It is a single active component. Put $k=|S|-|A|$. The vertical-run and sheet argument of [heights §2](heights.md#2-closed-edges) again gives $r(S)\le k$, $r(S_0)=0$. An exterior sheet has a free labeling choice only on components disconnected along that sheet from its frozen sides. Their number is bounded by the number of horizontal sheet closures in $S$. This estimate has no dependence on the number of sheets.

## 2. Anchors, passive gas and the cap limit

We record a useful counting observation. Start at the fixed point $(0,R,0)$ of the intact prism. To each terminal make two paths. Both stay on the perimeter of $A$ or outside it and between heights $-3$ and $m+2$. For a sheet, travel on the perimeter to its side at the right level, go out one step into the sheet, then horizontally along it to $x=L+1$ or $x=-L-1$. For the upper or lower terminal, at level $m+2$ or $-3$ go along the north side and out to the corresponding two $x$ extremes. Thus outside a cube of radius $O(R)$ the paths to the same terminal run in opposite $x$ directions. For any active component one terminal differs from the starting label for a witnessing gradient. The component must hit **both** paths to this terminal. Hence it has an edge within distance $C(R+d)$ of the origin when its diameter is $d$. This conclusion still holds for a connected record that retains all its edges on the perimeter or outside and connects them by bounded-range steps. Use the diameter of that record in place of $d$.

It follows that the number of full surfaces of total size $n=|A|+k$ is at most $C^n$ with an absolute constant. Order the component sizes by a composition of $n$. An active component of size $u$ has $u\ge 2R+1$, so there are at most $C u^3$ anchor choices and then at most $C^u$ connected sets. These counts apply at finite caps and in the uncapped cylinder.

Integrate the passive components by the gas of [surface §3](surface.md#3-integrating-out-the-droplets), using activities $a^{|C|}q^{\dim\mathcal L(C)}$ for passive sets only. By (U1) the relative weight is
$$
 a^k q^{r(S)}\exp\Delta(S)
 \tag{U2}
$$
with the same difference of log partition functions. All upper bounds in that expansion use only the size bound on the activity and bounded degree. In particular $|\Delta(S)|\le C(|A|+k)$ uniformly at sufficiently low temperature, counting the lists that touch $S$ or $S_0$.

For the uncapped cylinder the upper and lower terminals extend along the distant vertical sides. For fixed $L$ every finite closed pattern has the same gradient and terminal dimensions with sufficiently remote caps as without caps. Beyond the pattern on each end all sites connect horizontally to its terminal, so adding or removing the cap there leaves exactly the same choices of labels. In particular the $2R+1$ paths of §1 can reach the lateral terminals along distant horizontal runs in their own $x$ sections above or below every edge of the pattern. At each vertical inside column both ends likewise connect to the respective sides beyond the pattern. Square generation for finite cycles also persists. The bounds above therefore give the cap passage by dominated convergence at fixed $L,R$. For a fixed $S$ first use the rooted absolute summability for lists meeting that finite set or $S_0$. Then sum over $k$ using $C^{|A|+k}(a q)^k\exp(C(|A|+k))$, summable at an inverse temperature depending only on $q$. This gives the same total variation coupling for surface marginals as in heights §2. Given the finite surface, any specified family of passive droplets has conditional probability at most $(a q)^{\sum|C|}$ by deleting them.

The footprint argument of [surface §3](surface.md#3-integrating-out-the-droplets) applies in the uncapped system. In particular a list whose footprint lies in $A$ can be translated vertically there. Indeed the edges of each of its components are strictly away from the perimeter of $A$, since the footprint includes one extra step. All terminals remain connected to each other around the perimeter of $A$ when just that component is removed. Thus it is passive, and its gradient dimension is computed by the ordinary full-lattice square constraints on its edges. No dependence on absolute height enters its activity or its local touching rules.

## 3. Uniform interior and belt bounds

Use the belt $B$ of [heights §3](heights.md#3-treating-the-whole-rim-as-one-wall), and $d_x$ counting extra verticals in $A$, **all** verticals outside $A$, and incident horizontal edges of $S$. Use the same bad columns, $b_x$, footprints, positive expansion and walls as there. A good outside column has no edges of $S$ incident to it. Now at most $C|P|+C\sum_{x\in P} d_x$ surface edges need be charged for footprint $P$, with an absolute $C$. A good footprint outside has no edges of either surface, and a good inside footprint permits the vertical translation from §2. Thus the bound on $|\delta_P|$ preceding (W1) holds with any fixed exponent at sufficiently large $\beta$ depending only on $q$ and this exponent.

The joint deletion bound (W2) still holds for interior walls, with constants independent of $m$. We justify preservation of the active-component convention. Every good inside column has its only closure in $C_*$ from §1, so if there is any good inside column this top-bottom component is unique. All the collars of an interior wall consist of such columns. No other active component can enter the wall or its bounded complementary regions. To do so it must cross a collar, or be wholly inside, where it could not separate terminals since all terminals join around the rim. A square step across a collar requires a projected site of the collar, whose only incident closure belongs to $C_*$. In particular diagonal steps do not skip it, since each step lies in a single square and a square meeting the wall lies wholly in the wall and its one-step collar band.

On erasure of an interior wall the old pieces of $C_*$ remain joined through the flat restoration and shifted collar seams as in [walls §3](walls.md#3-erasing-a-wall). No other component touches these joins. All other components keep the same terminal images as before. The translated witness labels give admissibility. Since some component must still separate the upper and lower terminals, the restored component is active. The usual rank comparison works because the good collar labels are forced by the open verticals to the top and bottom, and all outside data stay fixed. This proves the claimed use of (W2).

For the new belt estimate, let $U$ be the wall containing $B$ and put
$$
 D=U\cup(\mathbb Z^2\setminus A),\qquad
 s=k_D+\sum_{P\ {\rm marked\ in}\ D}|P|.
$$
Here $k_D$ is the excess in $D$. Every marked footprint lies entirely in $D$ or entirely in one inside complementary component of $U$. Both endpoints of any horizontal closure belong to the same side of this partition. We claim, for any fixed $\epsilon>0$,
$$
 \Pr(s\ge\epsilon R)\le C e^{-cR}
 \tag{U3}
$$
at sufficiently low temperature depending on $q,\epsilon$ alone.

Delete all marks in $D$. Restore $S_0$ throughout $D$ and shift each inside complementary component of $U$ so its good collar has height $h$. This matches the witness labels on the joins, assigning the prescribed colors throughout the exterior pieces. The new surface is **one** square-connected component. Any surviving piece in a complementary component had a path in its old active component to the perimeter or outside by the terminal paths in §2. It therefore connects to its collar. The flat seam on $U\cap A$ and its inside collars is connected, since every point of $U\cap A$ reaches the inside belt by maximum-norm steps there, and the collars allow diagonal steps to be split. The resulting component is active by admissibility.

The possible loss $r(S)-r(S_{\rm new})$ is at most $C(R+s)$ independently of $m$. Preserve every old witness in the inside components by translation. The number of old bits forgotten in the columns of $U\cap A$ is bounded by their vertical-run count, at most $C(R+s)$ by (D1). In the exterior half-spaces every free vertical run uses an exterior vertical closure. In the exterior sheets the number of components without a terminal, before adding any contacts to $A$, is bounded by the number of sheet closures. Thus the remaining lost bits are bounded by $k_D$.

For a prescribed record the weight ratio before and after the operation is at most
$$
 \exp(-b s+C_q(R+s))
 \tag{U4}
$$
for arbitrarily large fixed $b$ at sufficiently large $\beta(q,b)$. This is the compensation and mark calculation following (D3), now using $\sum_{x\in D}b_x\le C(R+s)$ and the preceding rank bound. Although $D$ is unbounded, its nonzero $b_x$ are supported on the belt and on the projections of recorded edges. Undeleted marks retain their factors by the translation property in §2.

We give details of the uniform encoding required to sum (U4).

* Record $U$ as a connected set through the belt, at most $2s$ sites beyond $B$. Retain all edges of $S$ projecting into $D$ and the seam edges of its good inside collars. There are at most $C(R+s)$ retained edges. The collar heights allow the inverse translations.
* Within each old active component the retained edges are connected by steps of bounded range. Indeed an omitted excursion lies inside one complementary component of $U$ and its two attachment edges are on the same good collar, where the height is constant. Shorten it along the collar. Every crossing uses such an attachment because no horizontal closure meets the good collar. Components missing all collars are wholly retained by the terminal paths of §2.
* Each record piece belonging to one active component has size at least $2R+1$. This holds by §1 for a wholly retained component. Any component with omitted edges must be the one containing the good collar closures, hence it has retained verticals at least on the full inside perimeter of $A$. For a piece of size $u$ use the two path intersections from §2, which are retained, and the bounded-range connectivity just proved. The anchor has at most $Cu^3$ choices. Composition and the connected-set count thus give at most $C^{R+s}$ records of edges and belt shapes.
* The possible mark sets also number at most $C^{R+s}$. Each mark hits one of the recorded sites with $b_x>0$. The exponential product count for connected footprints in [walls §4](walls.md#4-encoding-and-the-probability-bound) applies by summing first through these $O(R+s)$ sites.

These records and the restored configuration determine the original surface and marks. Summing (U4) over the records with $s\ge\epsilon R$ proves (U3).

## 4. Correct height and completion

Take $\epsilon=1/100$ and suppose $s<\epsilon R$. As in [heights §4](heights.md#4-what-forces-the-correct-height), the inner complementary component containing $Q_{\lfloor 3R/4\rfloor}$ has a common collar height $g$. For each of the sheets $j=h-1,h$, take a ray with $|x|\le R/4$ on its own side, avoiding $U\setminus B$ and every site of $D$ with positive $d$. At most $2s+2k_D$ horizontal coordinates are excluded. The first belt column meets the stated collar and the adjacent inside columns on the ray force the same height up to the opening edge. The contact to the sheet and the **whole** continuation of the ray to its terminal are open in the complement of $S$, because all exterior edges of $S$ were charged to $s$. Thus the two sheets force $g=h$.

The interior argument of [heights §5](heights.md#5-passage-to-the-local-law) applies. For the passive droplets one needs coverage only in intact columns. Indeed, the gradient contribution of a passive component integrates with value zero on all terminals. If its value is nonzero at an inside vertex, the vertical paths from there toward both terminals must each hit this component. Hence the vertex lies in the component's coordinate box. Thus even in the perforated graph the same chain estimate applies to a disagreement path in the central cube. We use (U3) once and apply the unconditional interior-wall estimates for each chain. This proves the comparison at a temperature threshold independent of $m$. The common-color proof of heights §5 needs no temperature change beyond the ordinary cut count.

For a law on countably many heights, truncate to a finite interval with omitted mass tending to zero, assigning that mass to one retained component. The resulting error on **every** window is at most the omitted mass. At stage $n$ use a truncation with error below $1/n$ and then the finite choices in [the mixture proof](mixtures.md) to obtain the desired accuracy on the cube of radius $n$. Translate the construction for the chosen interval, enlarging the intact columns to include all earlier sites and this cube. The temperature bound is common to all truncations and the auxiliary windows can increase arbitrarily far. This proves the assertion.
