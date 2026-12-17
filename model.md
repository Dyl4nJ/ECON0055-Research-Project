# Model and derivations

[Overview](README.md) · [Parameter evidence](evidence.md) · [Numerical results](results/results.txt)

## 1. Uniform auditing

A researcher receives reward $r$ per paper. Careful verification produces $a$ papers and rushing produces $ma$, with $m>1$. Initially audits detect all errors. Subtracting the two expected payoffs gives

$$
\Delta U = U_R-U_V = a[(m-1)r-pF(me_R-e_V)].
$$

Rushing pays more below $p^*=(m-1)r/[F(me_R-e_V)]$. For a share $x$ rushing, output is $Na[1+(m-1)x]$. Uniform coverage is the smaller of one and capacity divided by output. When $0<p^*<1$ and both outcomes attract interior starts, the unstable threshold is

$$
x^*=\frac{K/(Nap^*)-1}{m-1}.
$$

At or below $K=Nap^*$ all interior starts approach rushing. At or above $K=Namp^*$ they approach verification. Pure states are stationary under imitation.

## 2. Imperfect detection and hidden effort

For strategy $s$, expected private cost conditional on audit is $c_s=b+F[f+(d-f)e_s]$. With $d=0.853$ and $f=0.029$, this gives $c_V=0.752$ and $c_R=2.400$. A type producing $a_t$ careful papers gains

$$
\Delta U_t=a_t[r-2c_Rp(2a_t)+c_Vp(a_t)]
$$

by rushing. Uniform indifference now occurs at $p^*=1/4.048$. At all V, baseline coverage is $1.8/6=0.30$. Multiplying output by $A$ and capacity by $A^\eta$ gives a critical multiplier $(0.30/p^*)^{1/(1-\eta)}$ for $\eta<1$. This gives 1.2144 at zero elasticity and 1.47476736 at elasticity one half.

## 3. Pooling

Write $x_L,x_H$ for each group's rushing share and $z=2^{-\gamma}$. At $(1,0)$ everyone publishes eight papers. With $k=K/N=1.8$, the budget fixes $p(8)=k/8$ and $p(4)=zp(8)$. The low type weakly prefers V when

$$
k\geq\frac{8r}{2c_R-c_Vz}.
$$

The capacity threshold declines from 1.97628 towards 1.66667. Holding capacity at 1.8 gives indifference at $\gamma\approx1.0807$.

## 4. Equilibrium selection

Within each type, $\dot x_t=x_t(1-x_t)\Delta U_t$. Under uniform auditing both shares fall if

$$
\frac{1.8}{6+2x_L+4x_H}>\frac{1}{4.048}
\quad\Longleftrightarrow\quad x_L+2x_H<0.6432.
$$

Both shares rise on the other side. The exact triangle covers $0.6432^2/4=10.342656\%$ of the square. The 100 by 100 midpoint grid places 1,024 starts inside it.

The binding budget is

$$
2(1-x_L)p(4)+4(x_L+1-x_H)p(8)+8x_Hp(16)=k.
$$

Before saturation, $p(8)=zp(16)$ and $p(4)=z^2p(16)$. Substitution gives

$$
p(16)=\frac{k}{2(1-x_L)z^2+4(x_L+1-x_H)z+8x_H}.
$$

The denominator increases in both shares. If this formula exceeds one, audit every sixteen-paper submission and distribute the residual capacity across the other classes. At the benchmark, eight-paper coverage cannot saturate.

## 5. Recovery from every interior start

At universal R the high type weakly prefers V precisely when

$$
k(2c_R-c_Vz)\geq r(8+4z)
\quad\Longleftrightarrow\quad
\gamma\geq\log_2(5.3536/0.64)\approx3.0644.
$$

Below this cutoff, both types prefer rushing near universal R. At or above it, every interior start has stronger high-type deterrence than at universal R. As the high share falls, its initial value bounds the payoff advantage of verification away from zero even if the low share reaches one. If sixteen-paper coverage saturates, deterrence is at least $2c_R-c_V=4.048>1$. The high rushing share therefore tends to zero.

On the edge $x_H=0$, pooling minimises eight-paper coverage. The low type's deterrence is at least $k(2c_R-c_Vz)/8>r$ for finite exponents satisfying the recovery condition. Continuity on that compact edge gives eventual convergence of the low rushing share to zero.

At fixed capacity the strict high-type incentive at universal rushing requires

$$
A<\frac{1.8(4.8-0.752z)}{8+4z}.
$$

This threshold is 1.037018 at $\gamma=4$. The supremum is 1.08 as progressivity increases without bound.

## 6. Welfare and strategic responses

When every researcher chooses $s$, let $Q_s$ be mean output. With valid-paper value $B_s$, harm $H$ and common audit costs,

$$
w_s=B_s(1-e_s)(Q_s-fk)-He_s(Q_s-dk)-(b+C)k.
$$

At baseline $B_V=1$, $B_R=q$, and $w_V-w_R=5.65041-8.96085q+2.39292H$. For $q=1$, equating the welfare levels gives

$$
H^*(A)=\frac{3.3+0.01044A^{\eta-1}}{2.7-0.30708A^{\eta-1}}.
$$

If all runs end at one of these two outcomes, the change in mean terminal welfare equals the change in the high-verification grid share times the welfare difference. The calculation excludes payoffs along adjustment paths.

At universal V, doubling output multiplies expected audits by $2^{1+\gamma}$, giving a ratio of 32 at $\gamma=4$. At universal R under the same rule, $p(16)=1.8/8.25$. An individual merging two of sixteen papers faces $p(15)=(15/16)^4p(16)$. With unchanged risk, the fifteen-paper payoff before merger costs is 8.93255 against 7.91796 under V. A merger costing less than approximately 1.01459 reverses the incentive. Collective consolidation would change the schedule.
