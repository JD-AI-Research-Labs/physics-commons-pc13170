# Arbitrary height laws on all three coordinate axes

For every $q\ge3$ and every sufficiently large finite $\beta$ depending **only on $q$**, all probability laws on
$$
 \{P^a:1\le a\le q\}
 \ \cup\
 \{P^{ab}_{i,t}:i\in\{1,2,3\},\ a\ne b,\ t\in\mathbb Z\}
$$
give deterministically attainable mixtures. The pin palette of [the finite-axis proof](axes.md) suffices. For example arbitrary probability laws on all heights, directions and orders of colors 1 and 2 can use just colors 1, 2 and 3 together with free sites.

It suffices to obtain the temperature threshold uniformly in $m$ in the finite problem of [axes §§1–2](axes.md). We may still take $R$ arbitrarily large **after** $m$ and $\beta$ are fixed. We use its geometry, notation and truncated gas throughout. Cost constants below are uniform in $m$ unless indicated. We compare *both* sums of weights to an auxiliary gas of ordinary wall records. This will remove a loss proportional to $mR$ in the previous belt estimate.

## 1. Only a bounded number of extra flags

First, at a threshold depending only on $q$, the first expansion of [axes §3](axes.md) gives, with probability tending to one,
$$
                     s\le C_{m,\beta,q} R .                       \tag{J1}
$$
To specify uniformity here, the number of mandatory projected sites in $B\cup M$ is $O((m+1)R)$, with an absolute constant. The number of other sites to encode is at most $2s$. The full edge count on $D$ and its good inner collars is thus $O((m+1)R+s)$. The record count is exponential in this quantity with an absolute base. Indeed the clipped components still have at least $cR$ edges each by the quadrant argument, and anchoring a connected component of size $u$ takes at most $Cu^3$ choices. The two terminal paths used for this bound stay in a cube of radius $O(R)$ up to their straight outgoing segments, irrespective of $m$ when $R\ge2m+10$. One need never specify the terminal itself to count sets through such an anchor. The mark compensation and footprint count have the same uniform bounds by [walls §4](walls.md). Also the rank loss is $O((m+1)R+s)$ by counting vertical runs, with the same absolute convention. By (X1) the cost in powers of $a$ is at least $k_D^+-|M|$. Hence the bound after summing at a given $s$ is
$$
          a^{-|M|}\exp\{-b s+C_q((m+1)R+s)\}
$$
with $b$ arbitrarily large at a threshold depending only on $b,q$. This suffices for (J1).

We now define extra flags from the **surface alone**. In the two strips $M$ flag an inside site $x$ with $d_x=0$ unless all the following tests hold.

* There is exactly one closure in its column, at absolute height below $R/4$.
* Its upper endpoint reaches the terminal of **some upper orthant** and its lower endpoint the terminal of **some lower orthant**, in the complement of $S$.

Write $J$ for these flags. Then, for fixed $m,\beta,q$, there is a constant $K_0$ such that
$$
                         \Pr(|J|>K_0)=o(1).                       \tag{J2}
$$

To see this use (J1) and erase all first-expansion interior walls at fixed $D$. This preserves the edges in the strips and leaves at most $s$ horizontal closures. It also suffices to check reachability in the reduced graph. A new path from a strip that uses a changed region must first reach the unchanged outside good collar of an outermost erased wall. Up to that visit the path was available before. The collar is in an intact quadrant and the reached vertex is connected vertically to the corresponding orthant terminal, with the same forced label before and after the deletions. The two colors being distinct, this terminal has the required sign. In the uncapped graph extend vertical paths horizontally beyond the finite surface as in [uniform §2](uniform.md).

Take the first coordinate in $K$ and the second outer. For each sign use the levels of that sign with absolute value between $R/8$ and $R/6$. If on both sides at least one straight positive-first-coordinate exit to an orthant terminal is clear, the vertical has exactly one closure between the two levels since $d_x=0$, and both endpoints have the required access. Failure thus uses at least $cR$ horizontal closures, with at most $|K|$ choices of starting column per row of the test as in (X2). Interchange horizontal coordinates and count the strip intersection without any test. This gives
$$
                         |J|\le |K|^2+C|K|s/R .
$$
This proves (J2).

## 2. A second expansion and its ordinary records

Forget the first marks. Use (W1) for the truncated gas with bad sites
$$
                    B\cup J\cup\{x:d_x>0\},
 \qquad b_x=d_x+\mathbf1_{\rm bad}.
$$
Good inside columns have one closure, with both tails forced to their corresponding signs. To compare two adjacent good inside columns choose a column in $M$ if available, otherwise either one. The horizontal bonds from both endpoints of its closure to the other column are present and open, using the height bound in $M$. The forced labels give equal heights. Thus a good footprint has constant height inside. If it meets $M$ this height has absolute value below $R/4$, so every retained list interacting with the seam or its reference lies within the intact region by the $R/100$ cutoff. If it avoids $M$ the original intact-quadrant argument applies at every height. Thus the footprint bound giving (W1) holds uniformly, as in [axes §5](axes.md). Keep a fixed footprint index set in the horizontal section, independent of the surface, and write $\sum_P t_P=\sum_x c_x b_x$ with bounded nonnegative $c_x$.

Use $U$ for the current belt wall containing $B$, and $D$ for its union with the whole exterior of $A$. For any other wall $V$ inside $A$ put
$$
                  u_V=k_V^++\sum_{P\ {\rm marked\ in}\ V}|P|,
 \qquad j_V=|J\cap V|.
$$
Then $|V|\le2u_V+j_V$. Keep the records of [walls §4](walls.md), relative to the outside collar, also specifying any flags in $V$. In particular use the edges over $V$ and its good collars, with marks. The reference level for an inside record is the common height of the collar in the unbounded complementary component. These records have at most $C^{u_V+j_V}$ possibilities through a specified projected site and height span at most $C(u_V+j_V)$.

Here every collar is good and all surface edges in this record are joined by bounded steps. Indeed each edge has a path in its active component to the perimeter or exterior by the terminal paths in [axes §2](axes.md). Stop when reaching the unbounded collar and shorten excursions into each hole by its connected collar of constant height. Movement between consecutive verticals on such a replacement costs zero height. The outside collar itself is connected at a common height. This proves the claimed encoding, including for records meeting the strips.

Fix a small absolute $\eta>0$. Call an inside wall ordinary when $j_V=0$ and $u_V<\eta R$. Any ordinary wall whose sites or collars meet $M$ has a site of its **outside** collar in $M$. Indeed $M$ is connected by nearest-neighbor steps to the belt within $M$. Start at the meeting site and follow such a path to the perimeter, taking the last exit from the wall if necessary. A starting point in a bounded complementary component also requires an exit. Thus the record has all its surface edges below $R/3$ in absolute height if $\eta$ is small enough.

These ordinary records have the usual relative weight
$$
   w(V)= a^{k_V^+}q^{r_V}
       \exp\left(-\sum_{x\in V}c_x b_x\right)
       \prod_{P\ {\rm marked\ in}\ V}(\exp(\delta_P+t_P)-1).
 \tag{J3}
$$
Here $r_V$ counts the free binary labeling dimensions inside $V$ given its collar. We spell out the locality.

1. For a record away from $M$ all verticals are intact with forced ends. For one meeting $M$, all closures over the record are strictly between levels near $\pm R/2$. Every vertex in the wall at each of these levels is connected by open edges to a collar at that level. Take a straight path until it first leaves $V$. Thus above and below the recorded part the labels are again fixed, with their ordinary values. In either case every column in $V$ has at least one closure and $r_V\le k_V^+$ by the vertical runs. The binary freedoms in the record factor from all other data because its collar is forced.
2. All list differences $\delta_P$ for marked $P\subset V$ are invariant under re-centering the record at outside height zero, and agree at every position where the record stays within the stated low range. Indeed each list that can contribute near $M$ fits in the intact band before and after re-centering by the cutoff and span estimates. Inside a quadrant the footprint argument works at arbitrary height. Passive status for these local lists follows from the perimeter paths. The index set and the $c_x$ are unchanged. Thus (J3) depends only on the relative record and its projected position.
3. By the compensation bound in [walls §4](walls.md), $w(V)\le e^{-b u_V}$, with $b$ arbitrarily large at sufficiently low temperature depending only on $b,q$.

## 3. A common denominator

Let $\mathcal Z$ sum $\prod_V w(V)$ over all families of ordinary records from §2 with projected supports at mutual maximum-norm distance at least two. The individual records may come from different surfaces. All avoid $B$ by at least the same distance. Empty families are included. In this abstract law the probability of any specified list of records is at most the product of its weights, by forgetting them. For $x\in A$ let $T_x$ be the sum of $u_V$ over records whose support contains or surrounds $x$, where surrounding means that $x$ belongs to a bounded complementary component. There are at most $C^u$ possible ordinary records of size $u$ affecting one $x$ in this sense. An anchor lies within $2u$ in maximum norm. Expanding the exponential moment as in [axes §4](axes.md) gives, for any fixed $p>0$ at sufficiently low temperature,
$$
                      \mathcal Z(T_x\ge t)\le C e^{-p t}\mathcal Z .
 \tag{J4}
$$
In this notation a restriction on $\mathcal Z$ denotes a partial sum.

Let $Z$ be the unrestricted truncated surface partition sum relative to $S_0$. With a constant independent of $m$ and of sufficiently large $\beta$,
$$
                            Z\ge \tfrac12 e^{-C R}\mathcal Z       \tag{J5}
$$
for large $R$. To prove it, keep only families with $\max T_x\le\eta R$, which by (J4) retain at least half the sum. Insert the records into the flat reference seam, starting from outermost walls. For each insertion match the height of the outside collar and give each complementary hole its specified flat height. These rules are consistent by the nearest-neighbor collar and nesting argument of [walls §3](walls.md). In particular a distinct wall lies entirely in one complementary component, owing to the separating one-step band. Where two collars overlap the inherited height is the same. The resulting edges lie below $R/10$ in absolute height, reducing $\eta$ as necessary and using $h\le m$ with $R$ large.

The insertion uses only ordinary full-lattice data between the two intact levels. Each record admits the required label extension with constant upper and lower tails by §2. In the full graph the low configuration thus has valid labels, since the belt and outside are unchanged. The horizontal levels near $\pm R/2$ connect everywhere to their respective orthant terminals. This gives the forced labels and in particular $J=\varnothing$ on the inserted surface. The rank is exactly the sum of the $r_V$. The surface remains a single active component. Indeed each record edge and every inner collar seam joins the outside collar by the compression argument of §2. For square connectivity use the successive verticals on each nearest-neighbor collar for every shortened excursion. Flat portions join to this network, and separation requires activity. Putting just the selected marks on this surface recovers the family as its inside walls. The marked contribution is exactly the product in $\mathcal Z$ times $\exp(-\sum_{x\in B} c_x)$, the compensation for the unmarked flat belt. This proves (J5).

## 4. Counting the remaining records

Restrict the second expansion to $|J|\le K_0$ as permitted by (J2). Write
$$
 s_D=k_D^++\sum_{P\ {\rm marked\ in}\ D}|P|,\qquad
 v=s_D+\sum_{V\ {\rm inside,\ not\ ordinary}}u_V .
$$
For each specified ordinary family $\mathcal V$ and integer $v$, the total weight of the completions is at most
$$
     C_{m,\beta,q} R^{C_{m,\beta,q}}
               \exp\{-b v + C_q(R+v)\}\prod_{V\in\mathcal V}w(V),
 \tag{J6}
$$
again with arbitrarily large $b$ at a threshold depending on $b,q$ alone and $C_q$ bounded independently of $b$. We give the counting and weight details.

**Belt and exterior.** Keep all their edges and marks and the good inside collars of $U$, at absolute heights. The number of projected sites in $U$ is $O(R+s_D+K_0)$. The number of recorded edges in the belt, exterior and collars has the same bound, since all exterior verticals are charged. In each active component the retained portion is connected by bounded steps as in [axes §3](axes.md), using the connected collars of common height. A component with omitted edges must meet such a collar. Its vertical closure in a good column there separates **some upper and lower orthant terminals** even if this column lies in the strips. Indeed take the two open paths from §1, or use intact verticals off the strips. Joined by that closure they form a walk between opposite terminal colors with only one edge in $S$. Since some single active component separates the two terminals, it must be this component.

There are at least $cR$ retained edges in that component. For each integer $u$ between $R/4$ and $R/2$, reach the horizontal perimeter of $A$ from the two orthant terminals at levels $u,-u$ respectively along horizontal rays in their orthants. Follow the perimeter at these two levels to a column chosen separately for each $u$, then use its vertical segment. The resulting paths are edge-disjoint and their projections are on or outside the perimeter. Uncut components have the required size by [axes §2](axes.md). As in §1 the two anchor tests are retained, so the possible data including footprint sets and projected shapes number at most $\exp(C(R+s_D+K_0))$.

**Other inside walls.** The number of nonordinary records is at most $K_0+v/(\eta R)$. Indeed each has a flag or has size at least $\eta R$. Use the relative encoding of §2, allowing $O(R^2)$ choices of a projected anchor per such record. Composing the total sizes and flag counts and absorbing $R^{C v/(\eta R)}$ into $\exp(Cv)$ at sufficiently large $R$ gives an upper bound $R^{C K_0}\exp(C(v+K_0))$. In particular uncharged flagged columns do not require any independent absolute height choice. The belt data and all the relative records determine every height. Start at the good collar of each inside complementary region of $U$, propagate its height through good columns and use the recorded height differences across the inside walls. More explicitly any inside wall has the belt in its unbounded complementary component. Its bounded holes stay on its own side of the belt. The outside and hole collars are nearest-neighbor connected and their differences are specified. Replacing a visit through a wall by these collar relations on any base path therefore determines the relative heights of all visited good sites, by the nesting argument of [comparison §3](comparison.md). Where a region has no walls the good columns agree by adjacency.

**Weights.** In (X1) the deficit is at most $K_0$. In addition to the ordinary ranks the rank is at most $C(v+K_0)$. Inside, every unflagged column of zero $d_x$ has both tails forced, including such columns in $B$. A column of positive $d_x$ costs at most $n_x+1\le 3d_x$ possible free runs. A flag can contribute at most two runs. Outside, every freedom is charged to a ray or sheet closure as in [axes §2](axes.md). Thus the extra rank uses only counted data. Drop the compensation factors outside (J3), which are at most one. For the remaining marked footprints the product estimate of [walls §4](walls.md) bounds their weight by
$$
     \exp\left(-b\sum |P|+ C(R+v+K_0)\right).
$$
Indeed the summed $b_x$ on these walls is at most $C(R+v+K_0)$, and the coefficient in $t_P$ can be taken to decay as rapidly as necessary. With $a$ sufficiently small this gives (J6).

## 5. Low surfaces at a common temperature

Choose a small absolute $\epsilon>0$ with $\epsilon<\eta$. The second expansion satisfies
$$
                 \Pr\big(v\ge\epsilon R\text{ or }
                        \max_{x\in A} T_x\ge\epsilon R\big)=o(1),   \tag{J7}
$$
where $T_x$ uses just the ordinary family. In fact for the first event sum (J6) over $v\ge\epsilon R$ and all ordinary families, then divide by (J5). For the second sum from $v=0$ and use also (J4) and the union bound. The common $\mathcal Z$ cancels. First choose $b,p$ large compared with $(C_q+C+1)/\epsilon$, then choose $\beta$ large depending only on these constants and $q$. The polynomial factors are harmless. Finally add the exceptional probability from (J2).

We finish the height argument on the good event of (J2),(J7). The wall $U$ extends by at most $2s_D+K_0$ sites beyond the belt. Its central inside component has a common good collar height $h$. Indeed for the test levels $h-1,h$ use the respective horizontal exits to their sheets in the positive or negative first-coordinate direction. Choose the second coordinate of either desired sign with absolute value between $R/4$ and $R/2$, avoiding projections of all $U\setminus B$ and all columns in $D$ with positive $d_x$ or a flag. There are at most $4s_D+2K_0$ exclusions. From the first inside collar at the belt these rays are open in the complement of $S$. The two terminal signs force exactly the indicated height by the same reasoning as [axes §5](axes.md).

Here is a direct check that **every** active component meets this collar. Denote the component containing the central collar seam by $C_*$. Choose horizontal levels with absolute values between $R/3$ and $R/2$, one on either side, with no horizontal closure in $D$ at those levels. Use the horizontal perimeter of $A$ at both levels. Every orthant terminal and every terminal of a vertical sheet joins one of these perimeters along a horizontal ray. Indeed a vertical sheet fixes one horizontal coordinate, prescribes the outer sign of the other and allows one of the chosen vertical levels. The perimeters themselves join through the chosen central collar column along the clear rows of the preceding paragraph, using only its unique vertical seam closure. Likewise every horizontal sheet attaches by a clear row of its own second-coordinate sign to a central collar column, from which a vertical segment reaches one of these levels and an open row leads back to the perimeter. All these walks avoid $S\setminus C_*$. Hence deleting any other component alone leaves all terminals connected, proving the claim.

The retained belt and exterior edges thus have height within $2s_D+2$ of $h$. Indeed excursions from an edge path into an inside complementary region of $U$ can be shortened along its collar seam with no height change. In the retained graph take a simple path to the central collar. Only horizontal closures can change its height and there are at most $s_D$ of them. At any projected inside site the additional height span relative to the adjoining belt collar is at most
$$
                           C(T_x+v+K_0)
$$
by the relative encoding of §2 and the nesting calculation of §4. Therefore all of $S$ lies at absolute heights below $R/10$ with probability tending to one, choosing $\epsilon$ small enough at the outset. Also each interior wall has size at most $\epsilon R$ on the same event, up to the fixed additive $K_0$ if flags were present. In fact on such a low surface all flags are absent because the planes near $\pm R/2$ connect the corresponding endpoints to orthant terminals.

The second expansion on low surfaces is exactly that of [axes §5](axes.md), so its specified-wall estimate (X5) applies with constants independent of $m$. That estimate uses only the full-lattice interior erasures and normalization by the unrestricted truncated partition sum. Take $\epsilon$ small compared with its fixed deletion margin. The local comparison of [axes §6](axes.md) now gives the desired weak limit. The only other temperature requirements are the cut and chamber estimates and the ordinary gas and chain estimates, all depending at most on $q$.

Finally approximate the joint law by truncating the heights simultaneously on all three axes as in [uniform §4](uniform.md). For a fixed truncation a common translation in the three coordinates brings the retained steps to $[0,m]$. The growing central cube can absorb any earlier sites and observation windows after undoing the translation. This gives one deterministic exhaustion at the stated fixed temperature.
