# Preparing two opposite phases by deterministic chambers

Use Potts edge factor $1+v\mathbf1_{\{\sigma_i=\sigma_j\}}$ with $v=e^\beta-1$. The argument needs only that $v$ be sufficiently large for fixed $q$. A free exterior site gives no interaction. All couplings used below are the original nearest-neighbor couplings.

Write $H^+=\{z\ge1\}$ and $H^-=\{z\le-2\}$ in $\mathbb Z^3$. Let $\mu_{a}^{+}$ and $\mu_{a}^{-}$ denote the respective half-space limits with the facing plane free and color $a$ on distant sides and cap. We first keep the central gap empty. We construct deterministic finite systems converging locally on the two half-spaces to
$$
 \tfrac12\mu_{1}^{+}\otimes\mu_{2}^{-}
 +\tfrac12\mu_{2}^{+}\otimes\mu_{1}^{-}. \tag{C1}
$$
This is a preparation step. The two missing layers are opened locally in the subsequent argument.

## 1. Free chambers with separated observation windows

Here is the finite-volume fact needed. Take a rectangular chamber of side lengths comparable to $N$, with all faces free. Take finitely many windows of bounded size along its faces, each receding from the face edges and from all the others as $N\to\infty$. Identify the local geometry at each window with a half-space by lattice symmetries. The limiting joint law in the windows is obtained by picking **one** uniform color for the chamber and sampling independent half-space laws of this color at the different windows. This applies also to windows containing sites at any fixed depth from their face.

We prove the fact, including the boundary condition at infinity. Expand the edge factors, calling an edge open when its $v$ term is taken. In the free case the weight of an edge set is proportional to $v^{\#\mathrm{open}}q^{\#\mathrm{clusters}}$, including singletons. Clusters get independent uniform colors. With a fixed monochrome outer boundary we can wire its sites together, giving their cluster the fixed color. The change from including that cluster in the cluster count is a constant. For any one edge, conditional on all others, its opening probability is $v/(v+1)$ for already connected endpoints and $v/(v+q)$ otherwise. In particular any prescribed $k$ edges are all closed with probability at most
$$
 \xi^k,\qquad \xi=q/(v+q).
$$
Adding wiring increases the edge law in stochastic order, by updating individual edges with common uniforms. The finite update chains converge since both outcomes have positive probability for every unfixed edge. Conditional on the edges outside a subgraph, the interior edge law has exactly the wiring induced by exterior connections, by counting clusters. In particular free box laws increase under enlargement on each fixed set of edges. This defines the free edge limit in a half-space.

**The free and wired edge limits agree.** We give a coupling argument for a box with a free bottom face, testing windows near the middle of that face. Denote the union of the lateral and top faces by $\Gamma$. Compare the free edge law with a law having arbitrary identifications on $\Gamma$. The argument also allows a random wiring arising by conditioning outside the box. Reveal edges adaptively in both laws using common uniform numbers and the respective conditional opening probabilities. The open edges of the free law stay a subset of those for the more wired law, by the conditional comparison just proved.

Start with the connected vertex set $S=\Gamma$. Reveal unrevealed edges having an endpoint at graph distance at most one from $S$, in a fixed priority order. Whenever an edge is closed in the free process, add both endpoints and a shortest connecting path to $S$, using deterministic tie breaking. Continue until no such edges remain. Every revealed closed edge of either process is then internal to $S$. For every component $U$ of the remaining vertices the sites in $U$ adjacent to $S$ are connected to one another by revealed open edges in both processes.

To justify the last assertion, the cut edges separating $U$ from the rest of the box form a connected set under adjacency of lying on a common elementary square. Indeed both sides of this cut are connected. If it had two or more square components, each would separately meet every square evenly and so itself be a cut. Elementary squares generate the cycle space of a rectangular lattice box, as is also seen by commuting coordinate steps and canceling backtracks. A nonempty proper subset of a cut with both sides connected cannot be a cut. For two separating edges on one square their endpoints in $U$ agree or are joined on it by at most two edges, each incident to one of these endpoints. Those edges have been revealed, and are open since an endpoint lies outside $S$. This proves the assertion.

Consequently, conditional on the revealed data, the remaining edges have identical laws in the two processes and can be coupled identically. Indeed each $U$ communicates with the rest only through one already connected group. Wiring such groups to each other elsewhere changes the cluster count by a constant independent of the unrevealed edges. Within $U$ the exposed edges are identical. The adaptive procedure is a valid coupling by sequential conditional sampling, with the next edge chosen from the common history.

Reaching the tested window with $S$ requires a chain of distinct closed edges starting near $\Gamma$, of length at least a constant times the distance to $\Gamma$, with bounded steps. In detail, assign each added site to its triggering closed edge, at distance at most one. Trace each triggering edge back to the earlier site of $S$ within distance one from an endpoint. This gives such a chain with strictly decreasing reveal times. Starting the count at the window, the number of these chains of length $k$ is at most $C^k$ for a fixed window. The closed-edge bound shows the failure probability tends to zero when $C\xi<1$. This proves agreement of the limits. For a fixed color one layer outside the box, one can condition first on the outer edges to get the required wiring on $\Gamma$.

**Separated windows for the edge law.** Put disjoint fixed-size half-boxes around the windows. The joint marginal of the chamber dominates the product of free laws in these half-boxes by the same conditional comparison. Each single-window marginal is bounded above by the free half-space edge limit since the chamber embeds in that half-space. Couple the product and chamber in order. The probability of a disagreement on the finitely many tested edges is at most the sum of the differences of their opening probabilities. Let the half-box sizes grow after the chamber size. This proves joint convergence to independent free half-space edge laws.

**Passing to colors.** For a tested vertex call its cluster large at scale $s$ if it reaches maximum-norm distance $s$ from the vertex. In a free chamber the probability that two prescribed vertices have different large clusters is at most $C e^{-cs}$, uniformly in their separation and in $N$. With a monochrome exterior the same bound holds for a single large cluster missing the wired boundary.

Here is the cut count. In the first case take an inclusion-minimal subset of the closed edges separating the two vertices. It is a cut with both sides connected, since a minimal edge separator leaves exactly the two components containing the terminals. In the wired case add a layer of vertices along the sides and cap, extending the box laterally and upwards by one. Wire this connected outer layer by fixing its internal edges open. This implements the prescribed color, including at the harmless added corner sites. Use a minimal closed cut separating the vertex from that layer. In both cases each side contains a set of diameter at least $s$ for $s$ fixed and $N$ large.

By the square connectivity of the cut proved above, a cut of $k$ edges lies in a coordinate box of side at most $2k+2$. If this is smaller than every chamber side, the complement of the coordinate box within the chamber is connected. For example choose a reference site outside its projections in all three coordinates. From any site of the complement hold an outside coordinate fixed while adjusting the others first. Hence one side of the cut is contained in the coordinate box. Thus $k\ge c s$ and the cut is within distance $Ck$ of a tested vertex. In the wired case the outer layer cannot be the enclosed side. If the coordinate box is larger, $k$ is already at least a constant times $N$ so both bounds hold as well for $s\le N$. The number of such connected cuts is at most $C^k$, by choosing an anchor near either tested vertex and traversing a spanning tree in the bounded-degree square adjacency graph. Summing $C^k\xi^k$ proves the estimates for large $v$.

At each fixed $s$ one can detect the large-cluster test and identify all smaller clusters at the tested sites by inspecting a bounded enlargement of the windows. Treat a cluster as large if any tested vertex in it passes the distance test. This convention can be checked locally since a cluster failing at a given vertex is visible in full there. Give a common color to all tested large clusters, uniform in the free chamber and prescribed in the wired one, and independent uniform colors to the remaining distinct clusters. At large $N$ this differs in law from the required coloring by at most $C e^{-cs}$ by the preceding estimates. The smaller clusters do not link different windows or touch a distant wired face. First let $N$ tend to infinity and then $s$ tend to infinity. In the limiting edge law the large-cluster tests decrease to membership in an infinite cluster. The coloring rule for a specified common color thus gives exactly the half-space law with that color imposed at infinity and the facing wall free. In a free chamber the single uniform common color gives the claimed conditional independence of windows.

For a single site on a free face let $\theta$ be its probability of belonging to an infinite cluster in the limiting half-space edge law. We have $\theta>0$ for large $v$. Indeed in the wired chamber the event of no connection to the outer layer requires a closed separating cut. The same count without the size restriction gives an upper bound $\sum_{k\ge1}C^k\xi^k<1$ for large $v$. Connection to the layer implies reaching every fixed distance for sufficiently large chambers. Use the agreement of edge limits and then increase the distance. In particular for chamber color $a$ the limiting single-site law on a free face is
$$
 \Pr(\sigma=c\mid a)=(1-\theta)/q+\theta\mathbf1_{\{c=a\}}. \tag{C2}
$$

## 2. Six rectangular chambers and their contacts

Arrange the boxes in two rows of three, with the cyclic labels
$$
 \begin{matrix}
 6&1&2\\
 5&4&3
 \end{matrix}.
$$
Their $x$ intervals have integer centers $-(2N+3),0,2N+3$ and radius $N$. All have $-N\le y\le N$. The top row has $1\le z\le N$ and the bottom row $-N-1\le z\le-2$. Each nearest pair is separated by two vacant layers.

For each consecutive pair in the cycle, including 6 and 1, use $J$ bridges across the common gap. **No** bridge joins 1 and 4. Each bridge consists of the two intervening lattice sites on a straight normal line between the facing walls, making a three-edge chain with two new spins. For horizontal bridges use $z$ nearest the middle of the row and for vertical bridges use $x$ at the corresponding column center. In each family take distinct $y$ coordinates at fixed separated fractions of $[-N,N]$ away from its ends, rounded to the lattice. For fixed $J$ this keeps all endpoints on any one chamber far from its edges, one another and the origin. There are no additional interactions between bridge sites.

Give the chambers respective preferred sets of colors
$$
 \{1,2\},\quad\{2,3\},\quad\{3,1\},\quad
 \{1,2\},\quad\{2,3\},\quad\{3,1\} .
$$
For each of the two preferred colors put $M$ exterior spins of that color just outside the outer cap of the chamber, on top for the top row and underneath for the bottom row. Use distinct separated fractions of the $y$ range for all $2M$ sites and the column center for $x$. Each fixed spin interacts with exactly one site inside. All other exterior sites are free. All separations needed in §1 follow by taking $N$ to infinity for fixed $J,M$.

## 3. The resulting color weights

Start with the product of six free chamber laws. The pins reweight their sites by $1+v\mathbf1_{\{\sigma=c\}}$. Sum out the two spins of each bridge. For endpoint colors $s,t$ the factor is the $(s,t)$ entry of $(\mathbf J+vI)^3$ where $\mathbf J$ is the all-ones matrix. It equals
$$
 a_0+v^3\mathbf1_{\{s=t\}},\qquad
 a_0=((q+v)^3-v^3)/q .
$$
For fixed $J,M$ the product of all such factors is bounded and strictly positive. Apply §1 simultaneously to all these sites and to fixed central observation windows in chambers 1 and 4. Conditional on the chamber colors, the interactions now average independently. By (C2) a pin gives a factor $1+v((1-\theta)/q+\theta\mathbf1_{\{c=a\}})$ for chamber color $a$. A bridge between chambers with colors $a,b$ gives a factor
$$
 a_0+v^3((1-\theta^2)/q+\theta^2\mathbf1_{\{a=b\}}).
$$
All faces have the same $\theta$ by symmetry. Thus the joint weight of chamber colors is proportional to
$$
 P^{M u} B^{J w},\qquad P,B>1 ,
$$
where $u$ counts chambers whose color is preferred, $w$ counts equal-color consecutive pairs in the cycle, and $P,B$ are the respective ratios of matching to nonmatching factors. Conditional on these labels the two central windows still have the independent half-space laws of their respective colors.

Let $M$ tend to infinity at fixed $J$, enforcing $u=6$. Each consecutive pair then has just one possible common color, and a chamber cannot match both neighbors. Therefore the matching pairs form a matching of the six-cycle. The maximum $w=3$ is attained precisely by the two perfect matchings. Their chamber color lists in order $1,\ldots,6$ are
$$
 (2,2,1,1,3,3),\qquad (1,3,3,2,2,1).
$$
As $J$ tends to infinity these have equal limiting weight, and the colors in positions 1 and 4 give (C1). The argument works for every fixed $q\ge3$.

All limits concern finite windows and bounded observables. Thus for any fixed finite modification in the gap near the origin one may first take the limits above and then make the modification by its finite positive reweighting, or equivalently include it in the finite systems from the start. In a diagonal exhaustion the next opening should include the locations of all earlier bridges in layers $z=0,-1$. The next chamber size can then be taken arbitrarily large to contain the earlier volume elsewhere and realize the desired finite-window accuracy.
