# Preparing a joint law on many independent chambers

This is an extension of the two-output preparation in [Bo Chen, CONVEX §§1–3](https://github.com/bochencs/pc13170-potts-3color-reversed-dobrushin-mixture/blob/d6305efbef0fb8021b9ce9970086d711980ce81f/CONVEX.md). The alphabet has $q\ge3$ elements. The edge weight is $1+v\mathbf1_{\sigma=\sigma'}$, $v=e^\beta-1$. We use finite $\beta$ large enough for both two- and three-dimensional chambers.

## 1. The outputs

Write $Q_R=[-R,R]^2\cap\mathbb Z^2$. Fix $m\ge1$ and $R\ge2$. For the moment leave the following pieces disjoint.

* Take the two half-spaces $z\ge m+2$ and $z\le-3$.
* For every $-1\le j\le m$ take one half-plane at height $z=j$. Keep $y\ge R+1$ for even $j$, and $y\le -R-1$ for odd $j$, with $x$ unrestricted.

A phase of any piece means the Potts law with a specified color at infinity and the exposed face or line free. For every joint distribution of the $m+4$ phase colors we can realize the mixture of the corresponding **independent** laws in all fixed windows of the pieces, using only deterministic exterior colors and free sites. Here and below a realization allows iterated limits of finite systems. All interactions between present sites are the ordinary nearest-neighbor bonds. The auxiliary sites leave every fixed window.

Truncate the pieces by $[-N,N]^3$, with free boundaries. We use [the free chamber lemma](chambers.md#1-free-chambers-with-separated-observation-windows) also for rectangles on a square lattice, and at interior points of either type of box. Indeed its proof uses connected cuts under elementary-square adjacency, proved by generation of the cycle space by squares, and connectedness of the complement in a box of a smaller coordinate box spanning none of its side lengths. Both facts hold unchanged in dimension two. In the interior version use boxes with all boundary faces available for the comparison with the wired edge law. The same minimal-cut count gives positive probability $\theta$ of infinite-cluster membership at each tested site, for either a flat free wall or the full lattice. In particular at separated points in the relative interiors of faces, conditional on the common color $a$ of a chamber, the independent limiting spin laws are
$$
 (1-\theta)/q+\theta \mathbf1_{s=a}.
$$
The value of $\theta$ may depend on the dimension. The same joint convergence applies to the fixed observation windows and these remote points. An observation window at a fixed depth from the face is included in a fixed window reaching that face.

## 2. Interactions on a finite set of labels

Take a path of $\ell$ bonds between free faces of two different chambers, with no side contacts. Alternatively let it end at an exterior pin of fixed color. Set $r=v/(q+v)$. Summing out the intermediate sites gives the matrix $(\mathbf J+vI)^\ell$, with $\mathbf J$ all ones. Thus, after averaging the separated face endpoints and discarding a constant, the contribution to the **logarithm** of the limiting weight is
$$
  J_\ell(\theta,\theta')\mathbf1_{a=b},\qquad
  J_\ell(\theta,\theta')=\log\frac{1+(q-1)\theta\theta' r^\ell}{1-\theta\theta' r^\ell}.
  \tag{T1}
$$
Use $\theta'=1$ for a pin. Each increment is strictly positive and tends to zero as $\ell\to\infty$. At fixed finite lengths and counts the summed path factors are bounded and strictly positive. Taking $N\to\infty$ first gives exactly the independent reweighting just described, without altering the observed pieces conditional on their colors. Repeated pin paths of a sufficiently large fixed length give any real function of one label to arbitrary accuracy, modulo an additive constant. Add a constant to make all entries nonnegative and round the counts. Only finitely many functions are needed at any fixed accuracy.

Here is a geometry permitting many interactions. Take one extra three-dimensional row box per logical variable, including the outputs, and one column box per variable. Use coordinates in the following ranges.

* Each row has $N+3\le x\le 2N$, $-N\le z\le N$ and a separate interval of $y$ in $[-N,N]$.
* Each column has $N+3\le z\le 2N$, $-N\le y\le N$ and a separate interval of $x$ in $[N+3,2N]$.

Intervals within each family have lengths and separations that are positive fixed fractions of $N$, with rounding. Keep away from the endpoints of the available range. Give each planar output a row interval on its own side of $y=0$. Each output meets its row across a gap for paths of three bonds in the $x$ direction. Use $z=j$ at a planar output and $z$ in the middle half of the vertical span at a three-dimensional output. Vary $y$ over separated fractions of the row interval. Every row meets every column across a gap for paths of three bonds in the $z$ direction, over the rectangle of their intersecting coordinate intervals. Use separate interior fractions of this rectangle. Pin paths can be placed on the bottom faces of the rows, extending downwards.

All prescribed endpoint separations on each chamber diverge for fixed counts and lengths. The planar outputs have no neighbors on vertically adjacent output or auxiliary layers at the path locations. In particular the first intermediate site of a horizontal path has exactly its one intended neighbor at $x=N$. Distinct paths are disjoint and nonadjacent. All other exterior sites are free.

To copy each output to its row, and each row to its column, let the counts for these equalities tend to infinity after the size limit, keeping the remaining interactions fixed. By (T1) every mismatch loses a diverging reward. Each assignment of the identified labels has exactly one matching expansion in copies. Thus we can work with a finite system of labels having arbitrary one-label scores and, between any distinct two, rewards of any nonnegative integer multiple of the **same** number $J=J_3(\theta_3,\theta_3)>0$, where $\theta_3$ is the three-dimensional flat-face value. We can restrict the alphabet of any auxiliary label to any given subset by a diverging one-label reward. These constraints can be taken as exact in the next calculation by taking these auxiliary limits at fixed scores there.

## 3. Arbitrary joint weights

Let the output tuple be $x=(x_1,\ldots,x_k)$, where here $k=m+4$. First take a strictly positive target weight $w_t$ for each tuple $t$. We will use the two colors 1 and 2 as true and false. We give details of computing the test $x_i=t_i$ because the couplings in (T1) always favor equality.

For a required color $a=t_i$ start with an auxiliary label in $\{a,b\}$, where $b=2$ if $a\ne2$, and $b=3$ if $a=2$. Pay $H$ for equality with $x_i$ and $H/2$ for choosing $b$. Here $H$ is a positive integer multiple of $J$. The unique best choice is $a$ for $x_i=a$, and $b$ otherwise, with gap at least $H/2$. Cancel the best score by a function of $x_i$. This tests the indicator in the ordered alphabet $(a,b)$.

To change between two ordered two-color alphabets sharing just one color $c$ in the same position, add a new label in the second alphabet. Give the pair the score
$$
 H\mathbf1_{u=v}-\tfrac H2(\mathbf1_{u=c}+\mathbf1_{v=c}).
$$
It is zero for equal truth values and $-H/2$ otherwise. If $a=1$ the first alphabet already works. For $a\notin\{1,2\}$ pass from $(a,2)$ to $(1,2)$. For $a=2$ use $(2,3),(1,3),(1,2)$ in order. With $H$ tending to infinity at fixed remaining scores, every tuple test therefore has a unique correct encoding, with the same total score zero for every output.

For each tuple $t$ introduce one additional label $Y_t$ in $\{1,2\}$. Denote the encoded tests by $B_{ti}$. Use the score
$$
 L\sum_i \big(\mathbf1_{Y_t=B_{ti}}-\mathbf1_{B_{ti}=2}\big)
 + (u_t-kL)\mathbf1_{Y_t=1},
 \qquad L\in J\mathbb N.
$$
This has the permitted form. At $Y_t=2$ the score is zero. At $Y_t=1$ it is $u_t-2L\,\#\{i:x_i\ne t_i\}$ in the correct encoding. Summing out $Y_t$ and multiplying over $t$ gives the weight
$$
 \prod_t\big(1+\exp(u_t-2L\,\#\{i:x_i\ne t_i\})\big).
 \tag{T2}
$$
Choose $C>1/\min_t w_t$ and $u_t=\log(Cw_t-1)$. As $L\to\infty$, (T2) tends to $Cw_x$ for every $x$. Zeros are obtained by approximating the target by positive weights.

All limits of label laws here are on fixed finite spaces. In an implementation for given precision, first choose the positive weights and $L$, next $H$, then sufficiently strong alphabet and copying constraints. Choose pin lengths and counts for the required total log-weight precision, and only then increase $N$. Every stage has finitely many paths. A connected finite volume can be arranged by using at least one path for each required positive equality and its copies. The auxiliary tests link all the outputs through each $Y_t$.

If the desired phase colors belong to a smaller palette of at least three colors, use only that palette in the calculation. One first suppresses all other colors by large equal rewards for the palette entries at each row. This works also when the underlying Potts model has more colors. In particular mixtures using only colors 1 and 2 can be prepared with exterior pins of colors 1, 2 and 3.
