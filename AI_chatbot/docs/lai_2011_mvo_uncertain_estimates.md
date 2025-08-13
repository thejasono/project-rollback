The Annals of Applied Statistics

2011, Vol. 5, No. 2A, 798-823

DOI: 10.1214/10-AOAS422

' Institute of Mathematical Statistics, 2011

## MEAN-VARIANCE PORTFOLIO OPTIMIZATION WHEN MEANS AND COVARIANCES ARE UNKNOWN 1

BY TZE LEUNG LAI, HAIPENG XING AND ZEHAO CHEN

Stanford University, SUNY at Stony Brook and Bosera Fund

Markowitz's celebrated mean-variance portfolio optimization theory assumes that the means and covariances of the underlying asset returns are known. In practice, they are unknown and have to be estimated from historical data. Plugging the estimates into the efficient frontier that assumes known parameters has led to portfolios that may perform poorly and have counterintuitive asset allocation weights; this has been referred to as the 'Markowitz optimization enigma.' After reviewing different approaches in the literature to address these difficulties, we explain the root cause of the enigma and propose a new approach to resolve it. Not only is the new approach shown to provide substantial improvements over previous methods, but it also allows flexible modeling to incorporate dynamic features and fundamental analysis of the training sample of historical data, as illustrated in simulation and empirical studies.

1. Introduction. The mean-variance (MV) portfolio optimization theory of Harry Markowitz (1952, 1959), Nobel laureate in economics, is widely regarded as one of the foundational theories in financial economics. It is a single-period theory on the choice of portfolio weights that provide the optimal tradeoff between the mean (as a measure of profit) and the variance (as a measure of risk) of the portfolio return for a future period. The theory, which will be briefly reviewed in the next paragraph, assumes that the means and covariances of the underlying asset returns are known. How to implement the theory in practice when the means and covariances are unknown parameters has been an intriguing statistical problem in financial economics. This paper proposes a novel approach to resolve the long-standing problem and illustrates it with an empirical study using CRSP (the Center for Research in Security Prices of the University of Chicago) monthly stock price data, which can be accessed via the Wharton Research Data Services at the University of Pennsylvania.

For a portfolio consisting of m assets (e.g., stocks) with expected returns µi , let wi be the weight of the portfolio's value invested in asset i such that ∑ m i = 1 wi = 1, and let w = (w 1 , . . . , wm) T , µ = (µ 1 , . . . , µm) T , 1 = ( 1 , . . . , 1 ) T . The portfolio

Received May 2009; revised September 2010.

1 Supported by NSF Grants DMS-08-05879 at Stanford University and DMS-09-06593 at SUNY, Stony Brook.

Key words and phrases. Markowitz's portfolio theory, efficient frontier, empirical Bayes, stochastic optimization.

return has mean w T µ and variance w T /Sigma1 w , where /Sigma1 is the covariance matrix of the asset returns; see Lai and Xing (2008), pages 67, 69-71. Given a target value µ ∗ for the mean return of a portfolio, Markowitz characterizes an efficient portfolio by its weight vector w eff that solves the optimization problem

<!-- formula-not-decoded -->

When short selling is allowed, the constraint w ≥ 0 (i.e., wi ≥ 0 for all i ) in (1.1) can be removed, yielding the following problem that has an explicit solution:

<!-- formula-not-decoded -->

where A = µ T /Sigma1 -1 1 = 1 T /Sigma1 -1 µ , B = µ T /Sigma1 -1 µ , C = 1 T /Sigma1 -1 1 , and D = BC -A 2 .

<!-- formula-not-decoded -->

Markowitz's theory assumes known µ and /Sigma1 . Since in practice µ and /Sigma1 are unknown, a commonly used approach is to estimate µ and /Sigma1 from historical data, under the assumption that returns are i.i.d. A standard model for the price Pit of the i th asset at time t in finance theory is geometric Brownian motion dPit /Pit = θi dt + σi dB (i) t , where { B (i) t , t ≥ 0 } is standard Brownian motion. The discretetime analog of this price process has returns rit = (Pit -Pi,t -1 )/Pi,t -1, and log returns log (Pit /Pi,t -1 ) = log ( 1 + rit ) ≈ rit that are i.i.d. N(θi -σ 2 i / 2 , σ 2 i ) . Under the standard model, maximum likelihood estimates of µ and /Sigma1 are the sample mean ̂ µ and the sample covariance matrix ̂ /Sigma1 , which are also method-of-moments estimates without the assumption of normality and when the i.i.d. assumption is replaced by weak stationarity (i.e., time-invariant means and covariances). It has been found, however, that replacing µ and /Sigma1 in (1.1) or (1.2) by their sample counterparts ̂ µ and ̂ /Sigma1 may perform poorly and a major direction in the literature is to find other (e.g., Bayes and shrinkage) estimators that yield better portfolios when they are plugged into (1.1) or (1.2). An alternative method, introduced by Michaud (1989) to tackle the 'Markowitz optimization enigma,' is to adjust the plug-in portfolio weights by incorporating sampling variability of ( ̂ µ , ̂ /Sigma1 ) via the bootstrap. Section 2 gives a brief survey of these approaches.

Let r t = (r 1 t , . . . , rmt ) T . Since Markowitz's theory deals with portfolio returns in a future period, it is more appropriate to use the conditional mean and covariance matrix of the future returns r n + 1 given the historical data r n , r n -1 , . . . based on a Bayesian model that forecasts the future from the available data, rather than restricting to an i.i.d. model that relates the future to the past via the unknown parameters µ and /Sigma1 for future returns to be estimated from past data. More importantly, this Bayesian formulation paves the way for a new approach that generalizes Markowitz's portfolio theory to the case where the means and covariances are unknown. When µ and /Sigma1 are estimated from data, their uncertainties should be incorporated into the risk; moreover, it is not possible to attain a target

level of mean return as in Markowitz's constraint w T µ = µ ∗ since µ is unknown. To address this root cause of the Markowitz enigma, we introduce in Section 3 a Bayesian approach that assumes a prior distribution for ( µ , /Sigma1 ) and formulates mean-variance portfolio optimization as a stochastic optimization problem. This optimization problem reduces to that of Markowitz when the prior distribution is degenerate. It uses the posterior distribution given current and past observations to incorporate the uncertainties of µ and /Sigma1 into the variance of the portfolio return w T r n + 1, where w is based on the posterior distribution. The constraint in Markowitz's mean-variance formulation can be included in the objective function by using a Lagrange multiplier λ -1 so that the optimization problem is to evaluate the weight vector w that maximizes E( w T r n + 1 ) -λ Var ( w T r n + 1 ) , for which λ can be regarded as a risk aversion coefficient. To compare with previous frequentist approaches that assume i.i.d. returns, Section 4 introduces a variant of the Bayes rule that uses bootstrap resampling to estimate the performance criterion nonparametrically.

To apply this theory in practice, the investor has to figure out his/her risk aversion coefficient, which may be a difficult task. Markowitz's theory circumvents this by considering the efficient frontier , which is the (σ, µ) curve of efficient portfolios as λ varies over all possible values, where µ is the mean and σ 2 the variance of the portfolio return. Investors, however, often prefer to use (µ -µ 0 )/σe , called the information ratio , as a measure of a portfolio's performance, where µ 0 is the expected return of a benchmark investment and σ 2 e is the variance of the portfolio's excess return over the benchmark portfolio; see Grinold and Kahn (2000), page 5. The benchmark investment can be a market portfolio (e.g., S&amp;P500) or some other reference portfolio, or a risk-free bank account with interest rate µ 0 (in which case the information ratio is often called the Sharpe ratio ). Note that the information ratio is proportional to µ -µ 0 and inversely proportional to σe , and can be regarded as the excess return per unit of risk. In Section 5 we describe how λ can be chosen for the rule developed in Section 3 to maximize the information ratio. Other statistical issues that arise in practice are also considered in Sections 5 and 6 where they lead to certain modifications of the basic rule. Among them are dimension reduction when m (number of assets) is not small relative to n (number of past periods in the training sample) and departures of the historical data from the working assumption of i.i.d. asset returns. Section 6 illustrates these methods in an empirical study in which the rule thus obtained is compared with other rules proposed in the literature. Some concluding remarks are given in Section 7.

2. Using better estimates of µ , /Sigma1 or weff to implement Markowitz's portfolio optimization theory. Since µ and /Sigma1 in Markowitz's efficient frontier are actually unknown, a natural idea is to replace them by the sample mean vector ̂ µ and covariance matrix ̂ /Sigma1 of the training sample. However, this plug-in frontier is no longer optimal because ̂ µ and ̂ /Sigma1 actually differ from µ and /Sigma1 , and

Frankfurter, Phillips and Seagle (1976) and Jobson and Korkie (1980) have reported that portfolios associated with the plug-in frontier can perform worse than an equally weighted portfolio that is highly inefficient. Michaud (1989) comments that the minimum variance (MV) portfolio w eff based on ̂ µ and ̂ /Sigma1 has serious deficiencies, calling the MV optimizers 'estimation-error maximizers.' His argument is reinforced by subsequent studies, for example, Best and Grauer (1991), Chopra, Hensel and Turner (1993), Canner et al. (1997), Simann (1997) and Britten-Jones (1999). Three approaches have emerged to address the difficulty during the past two decades. The first approach uses multifactor models to reduce the dimension in estimating /Sigma1 , and the second approach uses Bayes or other shrinkage estimates of /Sigma1 . Both approaches use improved estimates of /Sigma1 for the plug-in efficient frontier. They have also been modified to provide better estimates of µ , for example, in the quasi-Bayesian approach of Black and Litterman (1990). The third approach uses bootstrapping to correct for the bias of ̂ w eff as an estimate of w eff .

- 2.1. Multifactor pricing models . Multifactor pricing models relate the m asset returns ri to k factors f 1 , . . . , fk in a regression model of the form

<!-- formula-not-decoded -->

in which αi and β i are unknown regression parameters and /epsilon1 i is an unobserved random disturbance that has mean 0 and is uncorrelated with f := (f 1 , . . . , f k ) T . The case k = 1 is called a single-factor (or single-index ) model. Under Sharpe's (1964) capital asset pricing model (CAPM) which assumes, besides known µ and /Sigma1 , that the market has a risk-free asset with return rf (interest rate) and that all investors minimize the variance of their portfolios for their target mean returns, (2.1) holds with k = 1, αi = rf and f = rM -rf , where rM is the return of a hypothetical market portfolio M which can be approximated in practice by an index fund such as Standard and Poor's (S&amp;P) 500 Index. The arbitrage pricing theory (APT), introduced by Ross (1976), involves neither a market portfolio nor a risk-free asset and states that a multifactor model of the form (2.1) should hold approximately in the absence of arbitrage for sufficiently large m . The theory, however, does not specify the factors and their number. Methods for choosing factors in (2.1) can be broadly classified as economic and statistical, and commonly used statistical methods include factor analysis and principal component analysis; see Section 3.4 of Lai and Xing (2008).

- 2.2. Bayes and shrinkage estimators . Apopular conjugate family of prior distributions for estimation of covariance matrices from i.i.d. normal random vectors r t with mean µ and covariance matrix /Sigma1 is

<!-- formula-not-decoded -->

where IW m( /Psi1 , n 0 ) denotes the inverted Wishart distribution with n 0 degrees of freedom and mean /Psi1 /(n 0 -m -1 ) . The posterior distribution of ( µ , /Sigma1 ) given ( r 1 , . . . , r n) is also of the same form:

µ | /Sigma1 ∼ N ( ̂ µ , /Sigma1 /(n + κ) ) , /Sigma1 ∼ IW m ( (n + n 0 -m -1 ) ̂ /Sigma1 , n + n 0 ) , where ̂ µ and ̂ /Sigma1 are the Bayes estimators of µ and /Sigma1 given by ̂ µ = κ n + κ ν + n n + κ ¯ r , ̂ /Sigma1 = n 0 -m -1 n + n 0 -m -1 /Psi1 n 0 -m -1 (2.3) + n n + n 0 -m -1 { 1 n n ∑ i = 1 ( r t -¯ r )( r t -¯ r ) T + κ n κ ( ¯ r -ν )( ¯ r -ν ) T }

<!-- formula-not-decoded -->

Note that the Bayes estimator ̂ /Sigma1 adds to the MLE of /Sigma1 the covariance matrix κ( ¯ r -ν )( ¯ r -ν ) T /(n + κ) , which accounts for the uncertainties due to replacing µ by ¯ r , besides shrinking this adjusted covariance matrix toward the prior mean /Psi1 /(n 0 -m -1 ) .

̂ /Sigma1 = ˆ δ ̂ F + ( 1 - ˆ δ) S , (2.4) where ˆ δ is an estimator of the optimal shrinkage constant δ used to shrink the MLE toward the estimated structured covariance matrix ̂ F . Besides the covariance matrix F associated with a single-factor model, they also suggest using a constant correlation model for F in which all pairwise correlations are identical, and have found that it gives comparable performance in simulation and empirical studies. They advocate using this shrinkage estimate in lieu of S in implementing Markowitz's efficient frontier.

Simply using ¯ r to estimate µ , Ledoit and Wolf (2003, 2004) propose to shrink the MLE of /Sigma1 toward a structured covariance matrix, instead of using directly this Bayes estimator which requires specification of the hyperparameters µ , κ , n 0 and /Psi1 . Their rationale is that whereas the MLE S = ∑ n t = 1 ( r t - ¯ r )( r t - ¯ r ) T /n has a large estimation error when m(m + 1 )/ 2 is comparable with n , a structured covariance matrix F has much fewer parameters that can be estimated with smaller variances. They propose to estimate /Sigma1 by a convex combination of ̂ F and S :

The difficulty of estimating µ well enough for the plug-in portfolio to have reliable performance was pointed out by Black and Litterman (1990), who proposed the following pragmatic quasi-Bayesian approach to address this difficulty. Whereas Jorion (1986) had used earlier a shrinkage estimator similar to ̂ µ in (2.3), which can be viewed as shrinking a prior mean ν to the sample mean ¯ r (instead

of the other way around), Black and Litterman's approach basically amounted to shrinking an investor's subjective estimate of µ to the market's estimate implied by an 'equilibrium portfolio.' The investor's subjective guess of µ is described in terms of 'views' on linear combinations of asset returns, which can be based on past observations and the investor's personal/expert opinions. These views are represented by P µ ∼ N( q , /Omega1 ) , where P is a p × m matrix of the investor's 'picks' of the assets to express the guesses, and /Omega1 is a diagonal matrix that expresses the investor's uncertainties in the views via their variances. The 'equilibrium portfolio,' denoted by ˜ w , is based on a normative theory of an equilibrium market, in which ˜ w is assumed to solve the mean-variance optimization problem max w ( w T π -λ w T /Sigma1 w ) , with λ being the average risk-aversion level of the market and π representing the market's view of µ . This theory yields the relation π = 2 λ /Sigma1 ˜ w , which can be used to infer π from the market capitalization or benchmark portfolio as a surrogate of ˜ w . Incorporating uncertainty in the market's view of µ , Black and Litterman assume that π -µ ∼ N( 0 , τ /Sigma1 ) , in which τ ∈ ( 0 , 1 ) is a small parameter, and also set exogenously λ = 1 . 2; see Meucci (2010). Combining P µ ∼ N( q , /Omega1 ) with π -µ ∼ N( 0 , τ /Sigma1 ) under a working independence assumption between the two multivariate normal distributions yields the BlackLitterman estimate of µ :

̂ µ BL =[ (τ /Sigma1 ) -1 + P T /Omega1 -1 P ] -1 [ (τ /Sigma1 ) -1 π + P T /Omega1 -1 q ] , (2.5) with covariance matrix [ (τ /Sigma1 ) -1 + P T /Omega1 -1 P ] -1 . Various modifications and extensions of their idea have been proposed; see Meucci (2005), pages 426-437, Fabozzi et al. (2007), pages 232-253, and Meucci (2010). These extensions have the basic form (2.5) or some variant thereof, and differ mainly in the normative model used to generate an equilibrium portfolio. Note that (2.5) involves /Sigma1 , which Black and Litterman estimated by using the sample covariance matrix of historical data, and that their focus was to address the estimation of µ for the plug-in portfolio. Clearly Bayes or shrinkage estimates of /Sigma1 can be used instead.

- 2.3. Bootstrapping and the resampled frontier . To adjust for the bias of ̂ w eff as an estimate of w eff, Michaud (1989) uses the average of the bootstrap weight vectors:

<!-- formula-not-decoded -->

where ̂ w ∗ b is the estimated optimal portfolio weight vector based on the b th bootstrap sample { r ∗ b 1 , . . . , r ∗ bn } drawn with replacement from the observed sample { r 1 , . . . , r n } . Specifically, the b th bootstrap sample has sample mean vector ̂ µ ∗ b and covariance matrix ̂ /Sigma1 ∗ b , which can be used to replace µ and /Sigma1 in (1.1) or (1.2), thereby yielding ̂ w ∗ b . Thus, the resampled efficient frontier corresponds to plotting ¯ w T ̂ µ versus √ ¯ w T ̂ /Sigma1 ¯ w for a fine grid of µ ∗ values, where ¯ w is defined by (2.6) in which ̂ w ∗ b depends on the target level µ ∗ .

3. A stochastic optimization approach. The Bayesian and shrinkage methods in Section 2.2 focus primarily on Bayes estimates of µ and /Sigma1 (with normal and inverted Wishart priors) and shrinkage estimators of /Sigma1 . However, the construction of efficient portfolios when µ and /Sigma1 are unknown is more complicated than trying to estimate them as well as possible and then plugging the estimates into (1.1) or (1.2). Note in this connection that (1.2) involves /Sigma1 -1 instead of /Sigma1 and that estimating /Sigma1 as well as possible does not imply that /Sigma1 -1 is reliably estimated. Estimation of a high-dimensional m × m covariance matrix and its inverse when m 2 is not small compared to n has been recognized as a difficult statistical problem and attracted much recent attention; see, for example, Ledoit and Wolf (2004), Huang et al. (2006), Bickel and Lavina (2008) and Fan, Fan and Lv (2008). Some sparsity condition or a low-dimensional factor structure is needed to obtain an estimate which is close to /Sigma1 and whose inverse is close to /Sigma1 -1 , but the conjugate prior family (2.2) that motivates the (linear) shrinkage estimators (2.3) or (2.4) does not reflect such sparsity. For high-dimensional weight vectors ̂ w eff, direct application of the bootstrap for bias correction is also problematic.

<!-- formula-not-decoded -->

A major difficulty with the 'plug-in' efficient frontier (which uses S to estimate /Sigma1 and ¯ r to estimate µ ), its variants that estimate /Sigma1 by (2.4) and µ by (2.3) or the Black-Litterman method, and its 'resampled' version is that Markowitz's idea of using the variance of w T r n + 1 as a measure of the portfolio's risk cannot be captured simply by the plug-in estimates w T ̂ /Sigma1 w of Var ( w T r n + 1 ) and w T ̂ µ of E( w T r n + 1 ) . This difficulty was recognized by Broadie (1993), who used the terms true frontier and estimated frontier to refer to Markowitz's efficient frontier (with known µ and /Sigma1 ) and the plug-in efficient frontier, respectively, and who also suggested considering the actual mean and variance of the return of an estimated frontier portfolio. Whereas the problem of minimizing Var ( w T r n + 1 ) subject to a given level µ ∗ of the mean return E( w T r n + 1 ) is meaningful in Markowitz's framework, in which both E( r n + 1 ) and Cov ( r n + 1 ) are known, the surrogate problem of minimizing w T ̂ /Sigma1 w under the constraint w T ̂ µ = µ ∗ ignores the fact that both ̂ µ and ̂ /Sigma1 have inherent errors (risks) themselves. In this section we consider the more fundamental problem when µ and /Sigma1 are unknown and treated as state variables whose uncertainties are specified by their posterior distributions given the observations r 1 , . . . , r n in a Bayesian framework. The weights w in (3.1) are random vectors that depend on r 1 , . . . , r n . Note that if the prior distribution puts all its mass at ( µ 0 , /Sigma1 0 ) , then the minimization problem (3.1) reduces to Markowitz's portfolio optimization problem that assumes µ 0 and /Sigma1 0 are given. The Lagrange multiplier λ in (3.1) can be regarded as the investor's risk-aversion index when variance is used to measure risk.

3.1. Solution of the optimization problem (3.1). The problem (3.1) is not a standard stochastic optimization problem because of the term [ E( w T r n + 1 ) ] 2 in Var ( w T r n + 1 ) = E [ ( w T r n + 1 ) 2 ] - [ E( w T r n + 1 ) ] 2 . A standard stochastic optimization problem in the Bayesian setting is of the form max a ∈ A Eg( X , θ , a) , in which g( X , θ , a) is the reward when action a is taken, X is a random vector with distribution F θ , θ has a prior distribution and the maximization is over the action space A . The key to its solution is the law of conditional expectations Eg( X , θ , a) = E { E [ g( X , θ , a) | X ]} , which implies that the stochastic optimization problem can be solved by choosing a to maximize the posterior reward E [ g( X , θ , a) | X ]} . This key idea, however, cannot be applied to the problem of maximizing or minimizing nonlinear functions of Eg( X , θ , a) , such as [ Eg( X , θ , a) ] 2 that is involved in (3.1).

<!-- formula-not-decoded -->

Our method of solving (3.1) is to convert it to a standard stochastic control problem by using an additional parameter. Let W = w T r n + 1 and note that E(W) -λ Var (W) = h(EW,EW 2 ) , where h(x,y) = x + λx 2 -λy . Let WB = w T B r n + 1 and η = 1 + 2 λE(WB) , where w B is the Bayes weight vector. Then

Moreover, the last inequality is strict unless EW = EWB , in which case the first inequality is strict unless EW 2 = EW 2 B . This shows that the last term above is ≤ 0 or, equivalently,

<!-- formula-not-decoded -->

and that equality holds in (3.2) if and only if W has the same mean and variance as WB . Hence, the stochastic optimization problem (3.1) is equivalent to minimizing λE [ ( w T r n + 1 ) 2 ] -ηE( w T r n + 1 ) over weight vectors w that can depend on r 1 , . . . , r n . Since η = 1 + 2 λE(WB) is a linear function of the solution of (3.1), we cannot apply this equivalence directly to the unknown η . Instead we solve a family of standard stochastic optimization problems over η and then choose the η that maximizes the reward in (3.1).

To summarize, we can solve (3.1) by rewriting it as the following maximization problem over η :

<!-- formula-not-decoded -->

where w (η) is the solution of the stochastic optimization problem

<!-- formula-not-decoded -->

- 3.2. Computation of the optimal weight vector . Let µ n and V n be the posterior mean and second moment matrix given the set R n of current and past returns r 1 , . . . , r n . Since w is based on R n , it follows from E( r n + 1 | R n) = µ n and E( r n + 1 r T n + 1 | R n) = V n that

Without short selling, the weight vector w (η) in (3.3) is given by the following analog of (1.1):

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

which can be computed by quadratic programming (e.g., by quadprog in MATLAB ). When short selling is allowed but there are limits on short setting, the constraint w ≥ 0 can be replaced by w ≥ w 0, where w 0 is a vector of negative numbers. When there is no limit on short selling, the constraint w ≥ 0 in (3.5) can be removed and w (η) in (3.3) is given explicitly by

<!-- formula-not-decoded -->

where the second equality can be derived by using a Lagrange multiplier and

<!-- formula-not-decoded -->

Quadratic programming can be used to compute w (η) for more general linear and quadratic constraints than those in (3.5); see Fabozzi et al. (2007), pages 88-92.

Note that (3.5) or (3.6) essentially plugs the Bayes estimates of µ and V := /Sigma1 + µµ T into the optimal weight vector that assumes µ and /Sigma1 to be known. However, unlike the 'plug-in' efficient frontier described in the first paragraph of Section 2, we have first transformed the original mean-variance portfolio optimization problem into a 'mean versus second moment' optimization problem that has an additional parameter η . Putting (3.5) or (3.6) into

<!-- formula-not-decoded -->

which is equal to E [ w T (η) r ] -λ Var [ w T (η) r ] by (3.4), we can use Brent's method [Press et al. (1992), pages 359-362] to maximize C(η) . It should be noted that this argument implicitly assumes that the maximum of (3.1) is attained by some w and is finite. Whereas this assumption is satisfied when there are limits on short selling as in (3.5), it may not hold when there is no limit on short selling. In fact, the explicit formula of w (η) in (3.6) can be used to express (3.8) as a quadratic function of η :

<!-- formula-not-decoded -->

which has a maximum only if

<!-- formula-not-decoded -->

In the case E { (Bn -A 2 n Cn )(Bn -A 2 n Cn -1 ) } &gt; 0, C(η) has a minimum instead and approaches to ∞ as | η | → ∞ . In this case, (3.1) has an infinite value and should be defined as a supremum (which is not attained) instead of a maximum.

REMARK. Let /Sigma1 n denote the posterior covariance matrix given R n . Note that the law of iterated conditional expectations, from which (3.4) follows, has the following analog for Var (W) :

<!-- formula-not-decoded -->

Using /Sigma1 n to replace /Sigma1 in the optimal weight vector that assumes µ and /Sigma1 to be known, therefore, ignores the variance of w T µ n in (3.10), and this omission is an important root cause for the Markowitz optimization enigma related to 'plug-in' efficient frontiers.

<!-- formula-not-decoded -->

4. Empirical Bayes, bootstrap approximation and frequentist risk. For more flexible modeling, one can allow the prior distribution in the preceding Bayesian approach to include unspecified hyperparameters, which can be estimated from the training sample by maximum likelihood, or method of moments or other methods. For example, for the conjugate prior (2.2), we can assume ν and /Psi1 to be functions of certain hyperparameters that are associated with a multifactor model of the type (2.1). This amounts to using an empirical Bayes model for ( µ , /Sigma1 ) in the stochastic optimization problem (3.1). Besides a prior distribution for ( µ , /Sigma1 ) , (3.1) also requires specification of the common distribution of the i.i.d. returns to evaluate E µ , /Sigma1 ( w T r n + 1 ) and Var µ , /Sigma1 ( w T r n + 1 ) . The bootstrap provides a nonparametric method to evaluate these quantities, as described below.

4.1. Bootstrap estimate of performance . To begin with, note that we can evaluate the frequentist performance of asset allocation rules by making use of the bootstrap method. The bootstrap samples { r ∗ b 1 , . . . , r ∗ bn } drawn with replacement from the observed sample { r 1 , . . . , r n } , 1 ≤ b ≤ B , can be used to estimate its E µ , /Sigma1 ( w T n r n + 1 ) = E µ , /Sigma1 ( w T n µ ) and Var µ , /Sigma1 ( w T n r n + 1 ) = E µ , /Sigma1 ( w T n /Sigma1 w n) + Var µ , /Sigma1 ( w T n µ ) of various portfolios /Pi1 whose weight vectors w n may depend on r 1 , . . . , r n . In particular, we can use Bayes or other estimators for µ n and V n in (3.5) or (3.6) and then choose η to maximize the bootstrap estimate of E µ , /Sigma1 ( w T n r n + 1 ) -λ Var µ , /Sigma1 ( w T n r n + 1 ) . This is tantamount to using the empirical distribution of r 1 , . . . , r n to be the common distribution of the returns. In particular, using ¯ r for µ n in (3.5) and the second moment matrix n -1 ∑ n t = 1 r t r T t for V n in (3.6) provides a 'nonparametric empirical Bayes' variant, abbreviated by NPEB hereafter, of the optimal rule in Section 3.

- 4.2. A simulation study of Bayes and frequentist rewards . The following simulation study assumes i.i.d. annual returns (in %) of m = 4 assets whose mean vector and covariance matrix are generated from the normal and inverted Wishart prior distribution (2.2) with κ = 5, n 0 = 10, ν = ( 2 . 48 , 2 . 17 , 1 . 61 , 3 . 42 ) T and the hyperparameter /Psi1 given by

```
/Psi1 11 = 3 . 37 , /Psi1 22 = 4 . 22 , /Psi1 33 = 2 . 75 , /Psi1 44 = 8 . 43 , /Psi1 12 = 2 . 04 , /Psi1 13 = 0 . 32 , /Psi1 14 = 1 . 59 , /Psi1 23 =-0 . 05 , /Psi1 24 = 3 . 02 , /Psi1 34 = 1 . 08 .
```

We consider four scenarios for the case n = 6 without short selling. The first scenario assumes this prior distribution and studies the Bayesian reward for λ = 1 , 5 and 10. The other scenarios consider the frequentist reward at three values of ( µ , /Sigma1 ) generated from the prior distribution. These values, denoted by Freq 1, Freq 2, Freq 3, are as follows:

Freq 1: µ = ( 2 . 42 , 1 . 88 , 1 . 58 , 3 . 47 ) T , /Sigma1 11 = 1 . 17 , /Sigma1 22 = 0 . 82 , /Sigma1 33 = 1 . 37 , /Sigma1 44 = 2 . 86 , /Sigma1 12 = 0 . 79 , /Sigma1 13 = 0 . 84 , /Sigma1 14 = 1 . 61 , /Sigma1 23 = 0 . 61 , /Sigma1 24 = 1 . 23 , /Sigma1 34 = 1 . 35.

Freq 2: µ = ( 2 . 59 , 2 . 29 , 1 . 25 , 3 . 13 ) T , /Sigma1 11 = 1 . 32 , /Sigma1 22 = 0 . 67 , /Sigma1 33 = 1 . 43 , /Sigma1 44 = 1 . 03 , /Sigma1 12 = 0 . 75 , /Sigma1 13 = 0 . 85 , /Sigma1 14 = 0 . 68 , /Sigma1 23 = 0 . 32 , /Sigma1 24 = 0 . 44 , /Sigma1 34 = 0 . 61.

Freq 3: µ = ( 1 . 91 , 1 . 58 , 1 . 03 , 2 . 76 ) T , /Sigma1 11 = 1 . 00 , /Sigma1 22 = 0 . 83 , /Sigma1 33 = 0 . 35 , /Sigma1 44 = 0 . 62 , /Sigma1 12 = 0 . 73 , /Sigma1 13 = 0 . 26 , /Sigma1 14 = 0 . 36 , /Sigma1 23 = 0 . 16 , /Sigma1 24 = 0 . 50 , /Sigma1 34 = 0 . 14.

Table 1 compares the Bayes rule that maximizes (3.1), called 'Bayes' hereafter, with three other rules: (a) the 'oracle' rule that assumes µ and /Sigma1 to be known, (b) the plug-in rule that replaces µ and /Sigma1 by the sample estimates of µ and /Sigma1 , and (c) the NPEB (nonparametric empirical Bayes) rule described in Section 4.1 Note that although both (b) and (c) use the sample mean vector and sample covariance (or second moment) matrix, (b) simply plugs the sample estimates into the oracle rule while (c) uses the empirical distribution to replace the common distribution of the returns in the Bayes rule. For the plug-in rule, the quadratic programming procedure may have numerical difficulties if the sample covariance matrix is nearly singular. If it should happen, we use the default option of adding 0.005 I to the sample covariance matrix. Each result in Table 1 is based on 500 simulations, and the standard errors are given in parentheses. In each scenario, the reward of the NPEB rule is close to that of the Bayes rule and somewhat smaller than that of the oracle rule. The plug-in rule has substantially smaller rewards, especially for larger values of λ .

TABLE 1 Rewards of four portfolios formed from m = 4 assets

| λ   | (µ,/Sigma1)   | Bayes              | Plug-in            | Oracle             | NPEB               |
|-----|---------------|--------------------|--------------------|--------------------|--------------------|
| 1   | Bayes         | 0.0324 (2.47e - 5) | 0.0317 (2.55e - 5) | 0.0328 (2.27e - 5) | 0.0324 (2.01e - 5) |
|     | Freq 1        | 0.0332 (2.61e - 6) | 0.0324 (5.62e - 6) | 0.0332             | 0.0332 (2.56e - 6) |
|     | Freq 2        | 0.0293 (7.23e - 6) | 0.0282 (5.32e - 6) | 0.0298             | 0.0293 (7.12e - 6) |
|     | Freq 3        | 0.0267 (4.54e - 6) | 0.0257 (5.57e - 6) | 0.0268             | 0.0267 (4.73e - 6) |
| 5   | Bayes         | 0.0262 (2.33e - 5) | 0.0189 (1.21e - 5) | 0.0267 (2.02e - 5) | 0.0262 (1.89e - 5) |
|     | Freq 1        | 0.0272 (4.06e - 6) | 0.0182 (5.54e - 6) | 0.0273             | 0.0272 (2.60e - 6) |
|     | Freq 2        | 0.0233 (9.35e - 6) | 0.0183 (3.88e - 6) | 0.0240             | 0.0234 (1.03e - 5) |
|     | Freq 3        | 0.0235 (5.25e - 6) | 0.0159 (2.88e - 6) | 0.0237             | 0.0235 (5.27e - 6) |
| 10  | Bayes         | 0.0184 (2.54e - 5) | 0.0067 (7.16e - 6) | 0.0190 (2.08e - 5) | 0.0183 (2.23e - 5) |
|     | Freq 1        | 0.0197 (7.95e - 6) | 0.0063 (3.63e - 6) | 0.0199             | 0.0198 (4.19e - 6) |
|     | Freq 2        | 0.0157 (1.08e - 5) | 0.0072 (3.00e - 6) | 0.0168             | 0.0159 (1.13e - 5) |
|     | Freq 3        | 0.0195 (6.59e - 6) | 0.0083 (1.62e - 6) | 0.0198             | 0.0196 (5.95e - 6) |

4.3. Comparison of the (σ, µ) plots of different portfolios . The set of points in the (σ, µ) plane that correspond to the returns of portfolios of the m assets is called the feasible region . As λ varies over ( 0 , ∞ ) , the (σ, µ) values of the oracle rule correspond to Markowitz's efficient frontier which assumes known µ and /Sigma1 and which is the upper left boundary of the feasible region. For portfolios whose weights do not assume knowledge of µ and /Sigma1 , the (σ, µ) values lie on the right of Markowitz's efficient frontier. Figure 1 plots the (σ, µ) values of different portfolios formed from m = 4 assets without short selling and a training sample of size n = 6 when ( µ , /Sigma1 ) is given by the frequentist scenario Freq 1 above. Markowitz's efficient frontier is computed analytically by varying µ ∗ in (1.1) over a grid of values. The (σ, µ) curves of the plug-in, covariance-shrinkage [Ledoit and Wolf (2004)] and Michaud's resampled portfolios are computed by Monte Carlo, using 500 simulated paths, for each value of µ ∗ in a grid ranging from 2.0 to 3.47. The (σ, µ) curve of the NPEB portfolio is also obtained by Monte Carlo simulations with 500 runs, by using different values of λ &gt; 0 in a grid. This curve is relatively close to Markowitz's efficient frontier among the (σ, µ) curves of various portfolios that do not assume knowledge of µ and /Sigma1 , as shown in Figure 1. For the covariance-shrinkage portfolio, we use a constant correlation model for ̂ F in (2.4), which can be implemented by their software available at www.ledoit.net. Note that Markowitz's efficient frontier has µ values ranging from 2.0 to 3.47, which is the largest component of µ in Freq 1. The (σ, µ) curve of NPEB lies below the efficient frontier, and further below are the (σ, µ) curves of Michaud's, covarianceshrinkage and plug-in portfolios, in decreasing order. These (σ, µ) curves are what Broadie (1993) calls the actual frontiers .

The highest values 3.22, 3.22 and 3.16 of µ for the plug-in, covarianceshrinkage and Michaud's portfolios in Figure 1 are attained with a target value

FIG. 1. (σ,µ) curves of different portfolios .

<!-- image -->

µ ∗ = 3 . 47, and the corresponding values of σ are 1.54, 1.54 and 3.16, respectively. Note that without short selling, the constraint w T ̂ µ = µ ∗ used in these portfolios cannot hold if max1 ≤ i ≤ 4 ̂ µi &lt; µ ∗ . We therefore need a default option, such as replacing µ ∗ by min (µ ∗ , max1 ≤ i ≤ 4 ̂ µi) , to implement the optimization procedures for these portfolios. In contrast, the NPEB portfolio can always be implemented for any given value of λ . In particular, for λ = 0 . 001, the NPEB portfolio has µ = 3 . 470 and σ = 1 . 691.

5. Connecting theory to practice. While Section 4 has considered practical implementation of the theory in Section 3, we develop the methodology further in this section to connect the basic theory to practice.
2. 5.1. The information ratios and choice of λ . As pointed out in Section 1, the λ in Section 3 is related to how risk-averse one is when one tries to maximize the expected utility of a portfolio. It represents a penalty on the risk that is measured by the variance of the portfolio's return. In practice, it may be difficult to specify an investor's risk aversion parameter λ that is needed in the theory in Section 3.1. A commonly used performance measure of a portfolio's performance is the information ratio (µ -µ 0 )/σe , which is the excess return per unit of risk; the excess is measured by µ -µ 0, where µ 0 = E(r 0 ) , r 0 is the return

of the benchmark investment and σ 2 e is the variance of the excess return. We can regard λ as a tuning parameter, and choose it to maximize the information ratio by modifying the NPEB procedure in Section 3.2, where the bootstrap estimate of E µ , /Sigma1 [ w T (η) r ] -λ Var µ , /Sigma1 [ w T (η) r ] is used to find the portfolio weight w λ that solves the optimization problem (3.3). Specifically, we use the bootstrap estimate of the information ratio of w λ , and maximize the estimated information ratios over λ in a grid that will be illustrated in Section 6.

<!-- formula-not-decoded -->

5.2. Dimension reduction when m is not small relative to n . Another statistical issue encountered in practice is the large number m of assets relative to the number n of past periods in the training sample, making it difficult to estimate µ and /Sigma1 satisfactorily. Using factor models that are related to domain knowledge as in Section 2.1 helps reduce the number of parameters to be estimated in an empirical Bayes approach.

An obvious way of dimension reduction when there is no short selling is to exclude assets with markedly inferior information ratios from consideration. The only potential advantage of including them in the portfolio is that they may be able to reduce the portfolio variance if they are negatively correlated with the 'superior' assets. However, since the correlations are unknown, such advantage is unlikely when they are not estimated well enough. Suppose we include in the simulation study of Section 4.2 two more assets so that all asset returns are jointly normal. The additional hyperparameters of the normal and inverted Wishart prior distribution (2.2) are ν 5 =-0 . 014, ν 6 =-0 . 064, /Psi1 55 = 2 . 02, /Psi1 66 = 10 . 32, /Psi1 56 = 0 . 90, /Psi1 15 =-0 . 17, /Psi1 25 =-0 . 03, /Psi1 35 =-0 . 91, /Psi1 45 =-0 . 33, /Psi1 16 =-3 . 40, /Psi1 26 = -3 . 99, /Psi1 36 =-0 . 08 and /Psi1 46 =-3 . 58. As in Section 4.2, we consider four scenarios for the case of n = 8 without short selling, the first of which assumes this prior distribution and studies the Bayesian reward for λ = 1 , 5 and 10. Table 2 shows the rewards for the four rules in Section 4.2, and each result is based on 500 simulations. Note that the value of the reward function does not show significant change with the inclusion of two additional stocks, which have negative correlations with the four stocks in Section 4.2 but have low information ratios. This shows that excluding stocks with markedly inferior information ratios when there is no short selling can reduce m substantially in practice. In Section 6 we describe another way of choosing stocks from a universe of available stocks to reduce m .

5.3. Extension to time series models of returns . An important assumption in the modification of Markowitz's theory in Section 3.2 is that r t are i.i.d. with mean µ and covariance matrix /Sigma1 . Diagnostic checks of the extent to which this assumption is violated should be carried out in practice. The stochastic optimization theory in Section 3.1 does not actually need this assumption and only requires the

## T. L. LAI, H. XING AND Z. CHEN

TABLE 2 Rewards of four portfolios formed from m = 6 assets

| λ   | (µ,/Sigma1)   | Bayes              | Plug-in            | Oracle             | NPEB               |
|-----|---------------|--------------------|--------------------|--------------------|--------------------|
| 1   | Bayes         | 0.0325 (2.55e - 5) | 0.0318 (2.62e - 6) | 0.0331 (2.42e - 5) | 0.0325 (2.53e - 5) |
|     | Freq 1        | 0.0284 (1.59e - 5) | 0.0277 (1.31e - 5) | 0.0296             | 0.0285 (1.62e - 5) |
|     | Freq 2        | 0.0292 (8.30e - 6) | 0.0280 (7.95e - 6) | 0.0296             | 0.0292 (8.29e - 6) |
|     | Freq 3        | 0.0283 (1.00e - 5) | 0.0282 (9.11e - 6) | 0.0300             | 0.0283 (1.05e - 5) |
| 5   | Bayes         | 0.0255 (2.46e - 5) | 0.0183 (1.44e - 5) | 0.0263 (2.05e - 5) | 0.0254 (2.45e - 5) |
|     | Freq 1        | 0.0236 (1.99e - 5) | 0.0149 (6.48e - 6) | 0.0250             | 0.0237 (2.17e - 5) |
|     | Freq 2        | 0.0241 (9.34e - 6) | 0.0166 (3.61e - 6) | 0.0246             | 0.0243 (8.95e - 6) |
|     | Freq 3        | 0.0189 (2.09e - 5) | 0.0138 (1.45e - 5) | 0.0219             | 0.0208 (2.32e - 5) |
| 10  | Bayes         | 0.0171 (2.63e - 5) | 0.0039 (1.57e - 5) | 0.0180 (2.20e - 5) | 0.0171 (2.72e - 5) |
|     | Freq 1        | 0.0174 (2.06e - 5) | 0.0042 (5.19e - 6) | 0.0193             | 0.0177 (2.42e - 5) |
|     | Freq 2        | 0.0177 (1.12e - 5) | 0.0052 (6.34e - 6) | 0.0184             | 0.0180 (1.10e - 5) |
|     | Freq 3        | 0.0089 (2.79e - 5) | 0.0024 (1.33e - 5) | 0.0120             | 0.0094 (4.65e - 5) |

posterior mean and second moment matrix of the return vector for the next period in (3.4). Therefore, one can modify the 'working i.i.d. model' accordingly when the diagnostic checks reveal such modifications are needed.

Asimple method to introduce such modification is to use a stochastic regression model of the form

<!-- formula-not-decoded -->

where the components of x i,t -1 include 1, factor variables such as the return of a market portfolio like S&amp;P500 at time t -1, and lagged variables ri,t -1 , r i,t -2 , . . . . The basic idea underlying (5.2) is to introduce covariates (including lagged variables to account for time series effects) so that the errors /epsilon1 it can be regarded as i.i.d., as in the working i.i.d. model. The regression parameter β i can be estimated by the method of moments, which is equivalent to least squares. We can also include heteroskedasticity by assuming that /epsilon1 it = si,t -1 ( γ i )zit , where zit are i.i.d. with mean 0 and variance 1, γ i is a parameter vector which can be estimated by maximum likelihood or generalized method of moments, and si,t -1 is a given function that depends on ri,t -1 , r i,t -2 , . . . . Awell-known example is the GARCH ( 1 , 1 ) model

<!-- formula-not-decoded -->

Consider the stochastic regression model (5.2). As noted in Section 3.2, a key ingredient in the optimal weight vector that solves the optimization problem (3.1) is ( µ n , V n) , where µ n = E( r n + 1 | R n) and V n = E( r n + 1 r T n + 1 | R n) . Instead of the classical model of i.i.d. returns, one can combine domain knowledge of the m assets with time series modeling to obtain better predictors of for which γ i = (ωi, ai , bi ) .

future returns via µ n and V n . The regressors x i,t -1 in (5.2) can be chosen to build a combined substantive-empirical model for prediction; see Section 7.5 of Lai and Xing (2008). Since the model (5.2) is intended to produce i.i.d. /epsilon1 t = (/epsilon1 1 t , . . . , /epsilon1mt ) T , or i.i.d. z t = (z 1 t , . . . , zmt ) T after adjusting for conditional heteroskedasticity as in (5.3), we can still use the NPEB approach to determine the optimal weight vector, bootstrapping from the estimated common distribution of /epsilon1 t (or z t ). Note that (5.2) and (5.3) models the asset returns separately, instead of jointly in a multivariate regression or multivariate GARCH model which has too many parameters to estimate. While the vectors /epsilon1 t (or z t ) are assumed to be i.i.d., (5.2) [or (5.3)] does not assume their components to be uncorrelated since it treats the components separately rather than jointly. The conditional cross-sectional covariance between the returns of assets i and j given R n is given by

<!-- formula-not-decoded -->

for the model (5.2) and (5.3). Note that (5.3) determines s 2 i,n recursively from R n , and that z n + 1 is independent of R n and, therefore, its covariance matrix can be consistently estimated from the residuals ̂ z t . Under (5.2) and (5.3), the NPEB approach uses the following formulas for µ n and V n in (3.5):

µ n = ( ̂ β T 1 x 1 ,n , . . . , ̂ β T m x m,n) T , V n = µ n µ T n + ( ̂ si,n ̂ sj,n ̂ σij ) 1 ≤ i,j ≤ n, (5.5) in which ̂ β i is the least squares estimate of β i , and ̂ sl,n and ̂ σij are the usual estimates of sl,n and Cov (zi, 1 , zj, 1 ) based on R n . Further discussion of time series modeling for implementing the optimal portfolio in Section 3 will be given in Sections 6.2 and 7.

6. An empirical study. In this section we describe an empirical study of the out-of-sample performance of the proposed approach and other methods for meanvariance portfolio optimization when the means and covariances of the underlying asset returns are unknown. The study uses monthly stock market data from January 1985 to December 2009, which are obtained from the Center for Research in Security Prices (CRSP) database, and evaluates out-of-sample performance of different portfolios of these stocks for each month after the first ten years (120 months) of this period to accumulate training data. The CRSP database can be accessed through the Wharton Research Data Services at the University of Pennsylvania (http://wrds.wharton.upenn.edu). Following Ledoit and Wolf (2004), at the beginning of month t , with t varying from January 1995 to December 2009, we select m = 50 stocks with the largest market values among those that have no missing monthly prices in the previous 120 months, which are used as the training sample. The portfolios for month t to be considered are formed from these m stocks.

Note that this period contains highly volatile times in the stock market, such as around 'Black Monday' in 1987, the Internet bubble burst and the September 11 terrorist attacks in 2001, and the 'Great Recession' that began in 2007 with the

default and other difficulties of subprime mortgage loans. We use sliding windows of n = 120 months of training data to construct portfolios of the stocks for the subsequent month. In contrast to the Black-Litterman approach described in Section 2.2, the portfolio construction is based solely on these data and uses no other information about the stocks and their associated firms, since the purpose of the empirical study is to illustrate the basic statistical aspects of the proposed method and to compare it with other statistical methods for implementing Markowitz's mean-variance portfolio optimization theory. Moreover, for a fair comparison, we do not assume any prior distribution as in the Bayes approach, and only use NPEB in this study.

Performance of a portfolio is measured by the excess returns et over a benchmark portfolio. As t varies over the monthly test periods from January 1995 to December 2009, we can (i) add up the realized excess returns to give the cumulative realized excess return ∑ t l = 1 el up to time t , and (ii) use the average realized excess return and the standard deviation to evaluate the realized information ratio √ 12 ¯ e/se , where ¯ e is the sample average of the monthly excess returns and se is the corresponding sample standard deviation, using √ 12 to annualize the ratio as in Ledoit and Wolf (2004). Noting that the realized information ratio is a summary statistic of the monthly excess returns in the 180 test periods, we find it more informative to supplement this commonly used measure of investment performance with the time series plot of cumulative realized excess returns, from which the realized excess returns et can be retrieved by differencing.

We use two ways to construct the benchmark portfolio. The first follows that of Ledoit and Wolf (2004), who propose to mimic how an active portfolio manager chooses the benchmark to define excess returns. It is described in Section 6.1. The second simply uses the S&amp;P500 Index as the benchmark portfolio and Section 6.3 considers this case. Section 6.2 compares the time series of the returns of these two benchmark portfolios and explains why we choose to use the S&amp;P500 Index as the benchmark portfolio in conjunction with the time series model (5.2) and (5.3) for the excess returns in Section 6.3.

6.1. Active portfolios and associated optimization problems . In this section the benchmark portfolio consists of the m = 50 stocks chosen at the beginning of each test period and weights them by their market values. Let w B denote the weight of this value-weighted benchmark and w the weight of a given portfolio. The difference ˜ w = w -w B satisfies ˜ w T 1 = 0. An active portfolio manager would choose w that solves the following optimization problem instead of (1.1):

˜ ˜ in which C represents additional constraints for the manager, /Sigma1 is the covariance matrix of stock returns and ˜ µ ∗ is the target excess return over the value-weighted

<!-- formula-not-decoded -->

benchmark. The portfolio defined by w active is called an active portfolio . Since µ and /Sigma1 are typically unknown, putting a prior distribution on them in (6.1) leads to the following modification of (3.1):

max { E( ˜ w T r n + 1 ) -λ Var ( ˜ w T r n + 1 ) } subject to ˜ w T 1 = 0 . (6.2) This optimization problem can be solved by the same method as that introduced in Section 3.

Following Ledoit and Wolf (2004), we choose the constraint set C such that the portfolio is long only and the total position in any stock cannot exceed an upper bound c , that is, C ={ ˜ w : -w B ≤ ˜ w ≤ c 1 -w B } , with c = 0 . 1. We use quadratic programming to solve the optimization problem (6.1) in which µ and /Sigma1 are replaced, for the plug-in active portfolio, by their sample estimates based on the training sample in the past 120 months. The covariance-shrinkage active portfolio uses a shrinkage estimator of /Sigma1 instead, shrinking toward a patterned matrix that assumes all pairwise correlations to be equal [Ledoit and Wolf (2003)]. Similarly, we can extend Section 2.3 to obtain a resampled active portfolio, and also extend the NPEB approach in Section 4 to construct the corresponding NPEB active portfolio. Table 3 summarizes the realized information ratio √ 12 ¯ e/se for different values of annualized target excess returns ˜ µ ∗ and 'matching' values of λ whose choice is described below.

We first note that specified target returns ˜ µ ∗ may be vacuous for the plugin, covariance-shrinkage (abbreviated 'shrink' in Table 3) and resampled (abbreviated 'boot' for bootstrapping) active portfolios in a given test period. For ˜ µ ∗ = 0 . 01 , 0 . 015 , 0 . 02 , 0 . 03, there are 92, 91, 91 and 80 test periods, respectively, for which (6.1) has solutions when /Sigma1 is replaced by either the sample covariance matrix or the Ledoit-Wolf shrinkage estimator of the training data from the previous 120 months. Higher levels of target returns result in even fewer of the 180 test periods for which (6.1) has solutions. On the other hand, values of ˜ µ ∗ that are lower than 1% may be of little practical interest to active portfolio managers. When (6.1) does not have a solution to provide a portfolio of a specified type for a test period, we use the value-weighted benchmark as the portfolio for the test period. Table 3(a) gives the actual (annualized) mean realized excess returns 12 ¯ e to show the extent to which they match the target value ˜ µ ∗ , and also the corresponding annualized standard deviations √ 12 se , over the 180 test periods for the plug-in, covariance-shrinkage and resampled active portfolios constructed with the above modification. These numbers are very small, showing that the three portfolios differ little from the benchmark portfolio, so the realized information ratios that range from 0.24 to 0.83 for these active portfolios can be quite misleading if the actual mean excess returns are not taken into consideration.

We have also tried another default option that uses 10 stocks with the largest mean returns (among the 50 selected stocks) over the training period and puts equal weights to these 10 stocks to form a portfolio for the ensuing test period

## T. L. LAI, H. XING AND Z. CHEN

TABLE 3

Means and standard deviations ( in parentheses ) of the annualized realized excess returns over the value-based benchmark

| ˜ µ ∗                                                          | 0.01                                                           | 0.015                                                          | 0.02 - 1                                                       | 0.03 2 - 2                                                     |
|----------------------------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|
| λ                                                              | 2 2                                                            | 2                                                              | 2                                                              |                                                                |
| (a) All test periods by re-defining portfolios in some periods | (a) All test periods by re-defining portfolios in some periods | (a) All test periods by re-defining portfolios in some periods | (a) All test periods by re-defining portfolios in some periods | (a) All test periods by re-defining portfolios in some periods |
| Plug-in                                                        | 0.001 (4.7e - 3)                                               | 0.002 (7.3e - 3)                                               | 0.003 (9.6e - 3)                                               | 0.007 (1.4e - 2)                                               |
| Shrink                                                         | 0.003 (4.3e - 3)                                               | 0.004 (6.6e - 3)                                               | 0.006 (8.8e - 3)                                               | 0.011 (1.3e - 2)                                               |
| Boot                                                           | 0.001 (2.5e - 3)                                               | 0.001 (3.8e - 3)                                               | 0.001 (5.1e - 3)                                               | 0.003 (7.3e - 3)                                               |
| NPEB                                                           | 0.029 (1.2e - 1)                                               | 0.046 (1.3e - 1)                                               | 0.053 (1.5e - 1)                                               | 0.056 (1.6e - 1)                                               |
| (b) Test periods in which all portfolios are well defined      | (b) Test periods in which all portfolios are well defined      | (b) Test periods in which all portfolios are well defined      | (b) Test periods in which all portfolios are well defined      | (b) Test periods in which all portfolios are well defined      |
| Plug-in                                                        | 0.002 (6.6e - 3)                                               | 0.004 (1.0e - 2)                                               | 0.006 (1.4e - 2)                                               | 0.014 (1.9e - 2)                                               |
| Shrink                                                         | 0.005 (5.9e - 3)                                               | 0.008 (9.0e - 3)                                               | 0.012 (1.2e - 2)                                               | 0.021 (1.8e - 2)                                               |
| Boot                                                           | 0.001 (3.5e - 3)                                               | 0.003 (5.3e - 3)                                               | 0.003 (7.1e - 3)                                               | 0.006 (1.0e - 2)                                               |
| NPEB                                                           | 0.282 (9.3e - 2)                                               | 0.367 (1.1e - 1)                                               | 0.438 (1.1e - 1)                                               | 0.460 (1.1e - 2)                                               |

for which (6.1) does not have a solution. The mean realized excess returns 12 ¯ e when this default option is used are all negative (between -17.4% and -16.3%), while ˜ µ ∗ ranges from 1% from 3%. Table 3(a) also gives the means and standard deviations of the annualized realized excess returns of the NPEB active portfolio for four values of λ that are chosen so that the mean realized excess returns roughly match the values of ˜ µ ∗ over a grid of the form λ = 2 j ( -2 ≤ j ≤ 2 ) that we have tried. Note that NPEB has considerably larger mean excess returns than the other three portfolios.

Table 3(b) restricts only to the 80-92 test periods in which the plug-in, covariance-shrinkage and resampled active portfolios are all well defined by (6.1) for ˜ µ ∗ = 0 . 01 , 0 . 015 , 0 . 02 and 0.03. The mean excess returns of the plug-in, covariance-shrinkage and resampled portfolios are still very small, while those of NPEB are much larger. The realized information ratios of NPEB range from 3.015 to 3.954, while those of the other three portfolios range from 0.335 to 1.214 when we restrict to these test periods.

6.2. Value-weighted portfolio versus S&amp;P 500 Index and time series effects . The results for the plug-in and covariance-shrinkage portfolios in Table 3 are markedly different from those of Ledoit and Wolf (2004) covering a different period (February 1983-December 2002). This suggests that the stock returns cannot be approximated by the assumed i.i.d. model underlying these methods. In Section 5.3 we have extended the NPEB approach to a very flexible time series model (5.2) and (5.3) of the stock returns rit . The stochastic regression model (5.2) can incorporate important time-varying predictors in x it for the i th stock's performance at time t , while the GARCH model (5.3) for the random disturbances /epsilon1 it in (5.2) can incorporate dynamic features of the stock's idosyncratic variability. It

seems that a regressor such as the return ut of S&amp;P500 Index should be included in x it to take advantage of the co-movements of rit and ut . However, since ut is not observed at time t , one may need to have good predictors of ut which should consist not only of the past S&amp;P500 returns but also macroeconomic variables. Of course, stock-specific information such as the firm's earnings performance and forecast and its sector's economic outlook should also be considered. This means that fundamental analysis, as carried out by professional stock analysts and economists in investment banks, should be incorporated into the model (5.2). Since this is clearly beyond the scope of the present empirical study whose purpose is to illustrate our new statistical approach to the Markowitz optimization enigma, we shall focus on simple models to demonstrate the benefit of building good models for r t + 1 in our stochastic optimization approach.

In this connection, we first compare the S&amp;P500 Index with the value-weighted portfolio, which is the benchmark portfolio in Section 6.1. The top panel of Figure 2 gives the time series plots of the monthly returns (which are not annualized) of both portfolios during the test period. The S&amp;P500 Index has mean 0.006 and standard deviation 0.046 in this period, while the mean of the value-weighted portfolio is 0.0137 and its standard deviation is 0.045. The bottom panel of Figure 2 plots the time series of cumulative realized excess returns ∑ t l = 1 el over the S&amp;P500 Index, for the value-weighted portfolio and also for the four active portfolios in Table 3(a) under the column µ ∗ = 0 . 015 and λ = 2, during the test period (January 1995-December 2009). Unlike NPEBact, the cumulative realized excess returns of the other three active portfolios differ little from the value-weighted portfolio, as shown by the figure.

In view of the structural changes in the economy and the financial markets during this period, it appears difficult to find simple time series models that can reflect the inherent nonstationarity. If we use the S&amp;P500 Index ut as an alternative benchmark to the value-weighted portfolio used in Section 6.1, the excess returns eit = rit -ut may be able to exploit the co-movements of rit and ut to remove their common nonstationarity due to changes in macroeconomic variables. As an illustration, the top panel of Figure 3 gives the time series plots of returns of Sherwin-Williams Co. (SHW) and of the S&amp;P500 Index during this period, and the middle panel gives the time series plot of the excess returns. The Ljung-Box test, which involves autocorrelations of lags up to 20 months, has p -value 0.001 for the monthly returns of SHW and 0.267 for the excess returns, and therefore rejects the i.i.d. assumption for the actual but not the excess returns; see Section 5.1 of Lai and Xing (2008). This is also shown graphically by the autocorrelation functions in the bottom panel of Figure 3.

6.3. Using the S&amp;P 500 Index as benchmark portfolio and time series models of excess returns . The preceding section shows that using the S&amp;P500 Index as the benchmark portfolio has certain advantages over the value-weighted portfolio. In this section we consider the excess returns eit over the S&amp;P500 Index ut , which

FIG. 2. Time series plots of the monthly returns (Top) of the S&amp;P 500 Index and the value-weighted benchmark , and cumulative excess returns (Bottom) of the value-weighted benchmark ( abbreviated by Bench val ) and for active portfolios ( abbreviated by the subscript 'act' ) over the S&amp;P 500 Index .

<!-- image -->

<!-- image -->

we use as the benchmark portfolio, and fit relatively simple time series models to the training sample to predict the mean and volatility of eit for the test period. Instead of forming active portfolios as in Section 6.1, we follow traditional portfolio theory as described in Sections 1-3. Note that this theory assumes the constraint ∑ m i = 1 wi = 1 and, therefore, whereas active portfolio optimization considers weights ˜ wi = wi -wi,B that satisfy the constraint ∑ m i = 1 ˜ wi = 0. In view of (6.3), when the objective is to maximize the mean return of the portfolio subject to a constraint on the volatility of the excess return over the benchmark (which is related to achieving an optimal information ratio), we can replace the returns rit by the excess returns eit in the portfolio optimization problem (1.1) or (3.1). As explained in the second paragraph of Section 6.2, eit can be modeled by simpler stationary time series models than rit .

<!-- formula-not-decoded -->

The simplest time series model to try is the AR ( 1 ) model eit = αi + γi ei,t -1 + /epsilon1 it . Assuming this time series model for the excess returns, we can apply the NPEB

FIG. 3. Comparison of returns and excess returns . Top panel: returns of S&amp;P 500 Index ( black ) and SHW ( red ). Middle panel: excess returns ( blue ) of SHW . Bottom panel: Autocorrelations of returns ( red ) and excess returns ( blue ) of SHW ; the dotted lines represent rejection boundaries of 5 %-level tests of zero autocorrelation at indicated lag .

<!-- image -->

procedure in Section 5.3 to the training sample and thereby obtain the NPEBAR portfolio for the test sample. The AR ( 1 ) model uses x i,t -1 = ( 1 , e i,t -1 ) T as the predictor in a linear regression model for ei,t . To improve prediction performance, one can include additional predictor variables, for example, the return ut -1 of the S&amp;P500 Index in the preceding period. Assuming the stochastic regression model ei,t = ( 1 , e i,t -1 , ut -1 ) β i + /epsilon1 i,t , and the GARCH ( 1 , 1 ) model (5.3) for /epsilon1 i,t , we can apply the NPEB procedure to the training sample and thereby form the NPEBSRG portfolio for the test sample.

Instead of taking long-only positions (i.e., wi ≥ 0 for all i ), we also allow short selling, with the constraint wi ≥-0 . 05 for all i , to construct the following portfolios in this section. For the plug-in, covariance-shrinkage and resampled portfolios, which we abbreviate as in Figure 2 but without the subscript 'act' (for active), we use the annualized target return µ ∗ = 0 . 015 , 0 . 02 , 0 . 03, for which the problem (1.1) can be solved for all 180 test periods under the weight constraint; note that we use the mean return instead of the mean excess return as the target µ ∗ . For the NPEBAR and NPEBSRG portfolios, we use the training sample as in Section 5.1 to choose λ by maximizing the information ratio over the grid

FIG. 4. Realized cumulative excess returns over the S&amp;P 500 Index .

<!-- image -->

λ ∈ { 2 i : i =-3 , -2 , . . . , 6 } . Figure 4 plots the time series of cumulative realized excess returns over the S&amp;P500 Index during the test period of 180 months, for Plug-in, Shrink and Boot with µ ∗ = 0 . 015 and for NPEBAR and NPEBSRG. Table 4 gives the annualized realized information ratios, with the S&amp;P500 Index as the benchmark portfolio. The table also considers cases µ ∗ = 0 . 02 , 0 . 03, and further abbreviates Plug-in, Shrink and Boot by P, S, B, respectively.

6.4. Discussion . Our approach may perform much better if the investor can combine domain knowledge with the statistical modeling that we illustrate here. We have not done this in the present comparative study because using a purely

TABLE 4 Realized information ratios and average realized excess returns ( in square brackets ) with respect to the S&amp;P 500 Index

| µ ∗ = 0 . 015   | µ ∗ = 0 . 015   | µ ∗ = 0 . 015   | µ ∗ = 0 . 02   | µ ∗ = 0 . 02   | µ ∗ = 0 . 02   | µ ∗ = 0 . 03   | µ ∗ = 0 . 03   | µ ∗ = 0 . 03   | NPEB    | NPEB    |
|-----------------|-----------------|-----------------|----------------|----------------|----------------|----------------|----------------|----------------|---------|---------|
| P               | S               | B               | P              | S              | B              | P              | S              | B              | AR      | SRG     |
| 0.527           | 0.352           | 0.618           | 0.532          | 0.353          | 0.629          | 0.538          | 0.354          | 0.625          | 0.370   | 1.169   |
| [0.078]         | [0.052]         | [0.077]         | [0.078]        | [0.051]        | [0.078]        | [0.076]        | [0.050]        | [0.077]        | [0.283] | [0.915] |

empirical analysis of the past returns of these stocks to build the prediction model (5.2) would be a disservice to the power and versatility of the proposed approach, which is developed in Section 3 in a general Bayesian framework, allowing the skillful investor to make use of prior beliefs on the future return vector r n + 1 and statistical models for predicting r n + 1 from past market data. The prior beliefs can involve both the investor's and the market's 'views,' as in the Black-Litterman approach described in Section 2.2, for which the market's view is implied by the equilibrium portfolio. Note that Black and Litterman model the potential errors of these views by normal priors whose covariance matrices reflect the uncertainties. Our Bayesian approach goes one step further to account for these uncertainties by using the actual means and variances of the portfolio's return in the optimization problem (3.1), instead of the estimated means and variances in the plug-in approach.

A portfolio on Markowitz's efficient frontier can be interpreted as a minimumvariance portfolio achieving a target mean return, or a maximum-mean portfolio at a given volatility (i.e., standard derivation of returns). Portfolio managers prefer the former interpretation, as target returns are appealing to investors. In active portfolio management [Grinold and Kahn (2000)], this has led to the target excess return ˜ µ ∗ and the optimization problem (6.1). The empirical study in Section 6.1 shows that when the means and covariances of the stock returns are unknown and are estimated from historical data, putting these estimates in (6.1) may not provide a solution; moreover, the actual mean of the solution (when it exists) can differ substantially from µ ∗ .

˜ 7. Concluding remarks. The 'Markowitz enigma' has been attributed to (a) sampling variability of the plug-in weights (hence use of resampling to correct for bias due to nonlinearity of the weights as a function of the mean vector and covariance matrix of the stocks) or (b) inherent difficulties of estimation of high-dimensional covariance matrices in the plug-in approach. Like the plug-in approach, subsequent refinements that attempt to address (a) or (b) still follow closely Markowitz's solution for efficient portfolios, constraining the unknown mean to equal to some target returns. This tends to result in relatively low information ratios when no or limited short selling is allowed, as noted in Sections 4.3 and 6. Another difficulty with the plug-in and shrinkage approaches is that their measure of 'risk' does not account for the uncertainties in the parameter estimates. Incorporating these uncertainties via a Bayesian approach results in a much harder stochastic optimization problem than Markowitz's deterministic optimization problem, which we have been able to solve by introducing an additional parameter η .

Our solution of this stochastic optimization problem opens up new possibilities in extending Markowitz's mean-variance portfolio optimization theory to the case where the means and covariances of the asset returns for the next investment period are unknown. As pointed out in Section 5.3, our solution only requires the posterior mean and second moment matrix of the return vector for the next period, and one

can combine the Black-Litterman-type expert views with statistical modeling to develop Bayesian or empirical Bayes models with good predictive properties, for example, by using (5.2) with suitably chosen x i,t -1.

Acknowledgment. We thank the referees for their helpful comments and suggestions.

## SUPPLEMENTARY MATERIAL

Supplement: Matlab implementation of the NPEB method (DOI: 10.1214/ 10-AOAS422SUPP; .zip). The source code of our approach is provided.

## REFERENCES

- BEST, M. J. and GRAUER, R. R. (1991). On the sensitivity of mean-variance-efficient portfolios to changes in asset means: Some analytical and computational results. Rev. Fin. Stud. 4 315-342.
- BICKEL, P. J. and LEVINA, E. (2008). Regularized estimation of large covariance matrices. Ann. Statist. 36 199-227. MR2387969
- BLACK, F. and LITTERMAN, R. (1990). Asset Allocation: Combining Investor Views with Market Equilibrium . Goldman, Sachs and Co., New York.
- BRITTEN-JONES, M. (1999). The sampling error in estimates of mean-variance efficient portfolio weights. J. Finance 54 655-671.
- BROADIE, M. (1993). Computing efficient frontiers using estimated parameters. Ann. Oper. Res. 45 (Special Issue on Financial Engineering) 21-58.
- CANNER, N., MANKIW, G. and WEIL, D. N. (1997). An asset allocation puzzle. Amer. Econ. Rev. 87 181-191.
- CHOPRA, V. K., HENSEL, C. R. and TURNER, A. L. (1993). Massaging mean-variance inputs: Returns from alternative global investment strategies in the 1980s. Management Sci. 39 845-855. FABOZZI, F. J., KOLM, P. N., PACHAMANOVA, P. A. and FOCARDI, S. M. (2007). Robust Portfolio Optimization and Management . Wiley, New York.
- FAN, J., FAN, Y. and LV, J. (2008). High dimensional covariance matrix estimation using a factor model. J. Econometrics 147 186-197. MR2472991
- FRANKFURTER, G. M., PHILLIPS, H. E. and SEAGLE, J. P. (1976). Performance of the Sharpe portfolio selection model: A comparison. J. Financ. Quant. Anal. 6 191-204.
- GRINOLD, R. C. and KAHN, R. N. (2000). Active Portfolio Management , 2nd ed. McGraw-Hill, New York.
- HUANG, J. Z., LIU, N., POURAHMADI, M. and LIU, L. (2006). Covariance matrix selection and estimation via penalized normal likelihood. Biometrika 93 85-98. MR2277742
- JOBSON, J. D. and KORKIE, B. (1980). Estimation for Markowitz efficient portfolios. J. Amer. Statist. Assoc. 75 544-554. MR0590686
- JORION, P. (1986). Bayes-Stein estimation for portfolio analysis. J. Financ. Quant. Anal. 21 279292.
- LAI, T. L. and XING, H. (2008). Statistical Models and Methods for Financial Markets . Springer, New York. MR2434025
- LEDOIT, P. and WOLF, M. (2003). Improved estimation of the covariance matrix of stock returns with an application to portfolio selection. J. Empirical Finance 10 603-621.
- LEDOIT, P. and WOLF, M. (2004). Honey, I shrunk the sample covariance matrix. J. Portfolio Management 30 110-119.

MARKOWITZ, H. M. (1952). Portfolio selection. J. Finance 7 77-91.

## MEAN-VARIANCE PORTFOLIO OPTIMIZATION

MARKOWITZ, H. M. (1959). Portfolio Selection . Wiley, New York. MR0103768

MEUCCI, A. (2005).

Risk and Asset Allocation

. Springer, New York. MR2155219

MEUCCI, A. (2010). The Black-Litterman approach: Original model and extensions. In The Encyclopedia of Quantitative Finance (R. Cont, ed.) 1 196-199. Wiley, New York.

MICHAUD, R. O. (1989). Efficient Asset Management . Harvard Business School Press, Boston, MA. PRESS, W. H., TEUKOLSKY, S. A., WETTERLING, W. T. and FLANNERY, B. P. (1992). Numerical Recipes in C , 2nd ed. Cambridge Univ. Press, Cambridge. MR1201159

ROSS, S. A. (1976). The arbitrage theory of capital asset pricing. J. Econ. Theory 13 341-360. MR0429063

SHARPE, W. F. (1964). Capital asset prices: A theory of market equilibrium under conditions of risk. J. Finance 19 425-442.

SIMANN, Y. (1997). Estimation risk in portfolio selection: The mean variance model versus the mean absolute deviation model. Management Sci. 43 1437-1446.

T. L. LAI DEPARTMENT OF STATISTICS STANFORD UNIVERSITY PALO ALTO, CALIFORNIA 94305 USA E-MAIL: lait@stanford.edu

T. XING DEPARTMENT OF APPLIED MATHEMATICS AND STATISTICS STATE UNIVERSITY OF NEW YORK AT STONY BROOK STONY BROOK, NEW YORK 11794 USA E-MAIL: xing@ams.sunysb.edu

Z. CHEN BOSERA FUNDS SHENZHEN CHINA E-MAIL: zehao.chen@gmail.com