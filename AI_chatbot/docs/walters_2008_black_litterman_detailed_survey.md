## The Black-Litterman Model In Detail

Revised: February 16, 2009

© Copyright 2009 - Jay Walters, CFA jwalters@blacklitterman.org

## Abstract 1

In this paper  we survey the literature on the Black-Litterman model.  This paper provides a complete description of the model including full derivations from the underlying principles.  The model is derived both from Theil's Mixed Estimation model and from Bayes Theory.  The various parameters of the model are also considered, along with information on their computation or calibration.  Further consideration is given to several of the key papers, with worked examples illustrating the concepts.

## Introduction

The Black-Litterman model was first published by Fischer Black and Robert Litterman of Goldman Sachs in an internal Goldman Sachs Fixed Income document in 1990.  Their paper was then published in the Journal of Fixed Income in 1991.  A longer and richer paper was published in 1992 in the Financial Analysts Journal (FAJ).  The latter article was then republished by FAJ in the mid 1990's. Copies of the FAJ article are widely available on the Internet.  It provides the rationale for the methodology, and some information on the derivation, but does not show all the formulas or a full derivation.  It also includes a rather complex worked example based on the global equilibrium, see Litterman (2003) for more details on the methods required to solve this problem.  Unfortunately, because of their merging the two problems, their results are difficult to reproduce.

The Black-Litterman model makes two significant contributions to the problem of asset allocation. First, it provides an intuitive prior, the CAPM equilibrium market portfolio, as a starting point for estimation of asset returns.  Previous similar work started either with the uninformative uniform prior distribution or with the global minimum variance portfolio.  The latter method, described by Frost and Savarino (1986), and Jorion (1986), took a shrinkage approach to improve the final asset allocation. Neither of these methods has an intuitive connection back to the market,.  The idea that one could use 'reverse optimization' to generate a stable distribution of returns from the CAPM market portfolio as a starting point is a significant improvement to the process of return estimation.

Second, the Black-Litterman model provides a clear way to specify investors views and to blend the investors views with prior information.  The investor's views are allowed to be partial or complete, and the views can span arbitrary and overlapping sets of assets. The model estimates expected excess returns and covariances which can be used as input to an optimizer.  Prior to their paper, nothing similar had been published.  The mixing process (Bayesian and non-Bayesian) had been studied, but nobody had applied it to the problem of estimating returns.  No research linked the process of specifying views to the blending of the prior and the investors views.  The Black-Litterman model provides a quantitative framework for specifying the investor's views, and a clear way to combine those investor's views with an intuitive prior to arrive at a new combined distribution.

When used as part of an asset allocation process, the Black-Litterman model leads to more stable and

1 The author gratefully acknowledges feedback and comments from Attilio Meucci and Boris Gnedenko.

more diversified portfolios than plain mean-variance optimization.  Unfortunately using this model requires a broad variety of data, some of which may be hard to find.

First, the investor needs to identify their investable universe and find the market capitalization of each asset class.  Then, they need to identify a time series of returns for each asset class, and for the risk free asset in order to compute a covariance matrix of excess returns. Often a proxy will be used for the asset class, such as using a representative index, e.g. S&amp;P 500 Index for US Domestic large cap equities. The return on a short term sovereign bond, e.g US 13-week treasury bill,  would suffice for most United States investor's risk free rate.

Finding the market capitalization information for liquid asset classes might be a challenge for an individual investor, but likely presents little obstacle for an institutional investor because of their access to index information from the various providers.  Given the limited availability of market capitalization data for illiquid asset classes, e.g. real estate, private equity, commodities, even institutional investors might have a difficult time piecing together adequate market capitalization information. Return data for these same asset classes can also be complicated by delays and inconsistencies in reporting.  Further complicating the problem is the question of how to deal with hedge funds or absolute return managers. The question of whether they should be considered a separate asset class is beyond the scope of this paper.

Next, the investor needs to quantify their views so that they can be applied and new return estimates computed.  The views can be derived from quantitative or qualitative processes, and can be complete or incomplete, or even conflicting.

Finally, the outputs from the model need to be fed into a portfolio optimizer to generate the efficient frontier, and an efficient portfolio selected.  Bevan and Winkelmann (1999) provide a description of their asset allocation process (for international fixed income) and how they use the Black-Litterman model within that process.  This includes their approaches to calibrating the model and information on how they compute the covariance matrices.  Both Litterman, et al (2003) and Litterman and Winkelmann (1998) provide details on the process used to compute covariance matrices at Goldman Sachs.

The standard Black-Litterman model does not provide direct sensitivity of the prior to market factors besides the asset returns.  It is fairly simple to extend Black-Litterman to use a multi-factor model for the prior distribution.  Krishnan and Mains (2005) have provided extensions to the model which allow adding additional cross asset class factors which are not priced in the market.  Examples of such factors are a recession, or credit, market factor.  Their approach is general and could be applied to other factors if desired.

Most of the Black-Litterman literature reports results using the closed form solution for unconstrained optimization.   They also tend to use non-extreme views in their examples.  I believe this is done for simplicity, but it is also a testament to the stability of the outputs of the Black-Litterman model that useful results can be generated via this process.  As part of a investment process, it is reasonable to conclude that some constraints would be applied at least in terms of restricting short selling and limiting concentration in asset classes.  Lack of a budget constraint is also consistent with a Bayesian investor who may not wish to be 100% invested in the market due to uncertainty about their beliefs in the market.  This is normally considered as part of a two step process, first compute the optimal portfolio, and then determine position along the Capital Market Line.

For the ensuing discussion, we will describe the CAPM equilibrium distribution as the prior distribution, and the investors views as the conditional distribution.  This is consistent with the original

Black and Litterman (1992) paper. It also is consistent with our intuition about the outcome in the absence of a conditional distribution (no views in Black-Litterman terminology.)  This is the opposite of the way most examples of Bayes Theorem are defined, they start with a non-statistical prior distribution, and then add a sampled (statistical) distribution of new data as the conditional distribution. The mixing model we will use, and our use of normal distributions, will bring us to the same outcome independent of these choices.

## The Reference Model

The reference model for returns is the base upon which the rest of Black-Litterman is built.  It includes the assumptions about which variables are random, and which are not.  It also defines which parameters are modeled, and which are not modeled.  Most importantly, many authors of papers on the BlackLitterman model use an alternative reference model, not the one which was initially specified in Black and Litterman (1992), or He and Litterman (1999).

We start with normally distributed expected returns

- (1) E  r ~ N  , 

The fundamental goal of the Black-Litterman model is to model these expected returns, which are assumed to be normally distributed with mean μ and variance Σ.  Note that we will need both of these values, the expected returns and covariance matrix later as inputs into a Mean-Variance optimization.

We define μ, the mean return, as a random variable itself distributed as

<!-- formula-not-decoded -->

π is our estimate of the mean and Σ π is the variance of our estimate from the mean return μ.  Another way to view this simple linear relationship is shown in the formula below.

- (2) =

Formula (2) may seem to be incorrect with π on the left hand side, however our estimate (π) varies around the actual value (μ) with a disturbance value (ε), so the formula is correctly specified.

ε is normally distributed with mean 0 and variance Σ π .  ε is assumed to be uncorrelated with μ.  We can complete the reference model by defining Σ r as the variance of our estimate π.  From formula (2) and the assumption above that ε and μ are not correlated, then the formula to compute Σ r is

- (3)  r = 

Formula (3) tells us that the proper relationship between the variances is (Σ r ≥ Σ, Σ π ).

We can check the reference model at the boundary conditions to ensure that it is correct.  In the absence of estimation error, e.g. ε ≡ 0 , then Σ r = Σ. As our estimate gets worse, e.g. Σ π increases, then Σ r increases as well.

The reference model for the Black-Litterman model expected return is

- (4) E  r ~ N  ,  r 

A common misconception about the Black-Litterman reference model is that formula (1) is the reference model, and that μ is not random.  We will address this model later, in the section entitled the Alternate Reference Model.  Many authors approach the problem from this point of view so we cannot neglect it.  When considering results from Black-Litterman implementations it is important to

understand which reference model is being used in order to understand how the various parameters will impact the results.

## Computing the CAPM Equilibrium Returns

As previously discussed, the prior distribution for the Black-Litterman model is the estimated mean excess return from the CAPM equilibrium. The process of computing the CAPM equilibrium excess returns is straight forward.

CAPM is based on the concept that there is a linear relationship between risk (as measured by standard deviation of returns) and return.  Further, it requires returns to be normally distributed. This model is of the form

- (5) E  r = r f  r m 

Where

- r f The risk free rate.
- r m The excess return of the market portfolio.
-  A regression coefficient computed as

<!-- formula-not-decoded -->

-  The residual, or asset specific (idiosyncratic) excess return.

Under the CAPM theory the idiosyncratic risk associated with an asset's α is uncorrelated with the α from other assets and this risk can be reduced through diversification.  Thus the investor is rewarded for the systematic risk measured by β, but is not rewarded for taking idiosyncratic risk associated with α.

The Two Fund Separation Theorem, closely related to CAPM theory states that all investors should hold two assets, the CAPM market portfolio and the risk free asset.  The line drawn in standard deviation/return space between the risk free rate and the CAPM market portfolio is called the Capital Market Line.  Depending on their risk aversion all investors will hold a portfolio on this line, with an arbitrary fraction of their wealth in the risky asset, and the remainder in the risk-free asset.  All investors share the same risky portfolio, the CAPM market portfolio.  The CAPM market portfolio is on the efficient frontier, and has the  maximum Sharpe Ratio 2  of any portfolio on the efficient frontier. All investors should hold a portfolio on this line, because they hold a mix of the risk free asset and the market portfolio.  Because all investors hold only the market portfolio for their portfolio of risky assets, at equilibrium the market capitalizations of the various assets will determine their weights in the market portfolio.

Since we are starting with the market portfolio, we will be starting with a set of weights which naturally sum to 1.  The market portfolio only includes risky assets, because by definition investors are rewarded only for taking on systematic risk.  In the CAPM model, the risk free asset with β = 0 will not be in the market portfolio.

We will constrain the problem by asserting that the covariance matrix of the returns, Σ, is known.  In practice, this covariance matrix is computed from historical return data.  It could also be estimated, however there are significant issues involved in estimating a consistent covariance matrix.  There is a

2 The Sharpe Ratio is the excess return divided by the excess risk, or (E(r) - r f ) / σ.

rich body of research which claims that mean variance results are less sensitive to errors in estimating the variance and that the population covariance is more stable over time than the returns, so relying on historical covariance data should not introduce excessive model error.  By computing it from actual data we know that the resulting covariance matrix will be positive definite.  It is possible when estimating a covariance matrix to create one which is not positive definite, and thus not-realizable.

For the rest of this section, we will use a common notation, similar to that used in He and Litterman (1999) for all the terms in the formulas.  Note that this notation is different, and conflicts, with the notation used in the section on Bayesian theory.

Here we derive the equations for 'reverse optimization' starting from the quadratic utility function

<!-- formula-not-decoded -->

- U Investors utility, this is the objective function during portfolio optimization.
- w Vector of weights invested in each asset
- Π Vector of equilibrium excess returns for each asset
- δ Risk aversion parameter of the market
- Σ Covariance matrix for the assets

U is a concave function, so it will have a single global maxima. If we maximize the utility with no constraints, there is a closed form solution. We find the exact solution by taking the first derivative of (6) with respect to the weights (w) and setting it to 0.

<!-- formula-not-decoded -->

Solving this for  Π (the vector of excess returns) yields:

- (7) Π = δΣw

In order to use formula (7) we need to have a value for δ , the risk aversion coefficient of the market. Most of the authors specify the value of δ that they used. Bevan and Winkelmann (1998) describe their process of calibrating the returns to an average sharpe ratio based on their experience.  For global fixed income (their area of expertise) they use a sharpe ratio of 1.0.  Black and Litterman (1992) use a Sharpe ratio closer to 0.5 in the example in their paper.

We can find δ by multiplying both sides of (7) by w T  and replacing vector terms with scalar terms.

<!-- formula-not-decoded -->

- (8) δ = (E(r) - r f ) / σ 2
2. E(r) Total return on the market portfolio (E(r) = w T Π + r f )
3. r f Risk free rate
4. σ -2 Variance of the market portfolio (σ 2  = w T Σw)

As part of our analysis we must arrive at the terms on the right hand side of formula (8); E(r), r f , and σ 2.  in order to calculate a value for δ. Once we have a value for δ, then we plug w, δ and Σ  into formula (7) and generate the set of equilibrium asset returns.  Formula (7) is the closed form solution to the reverse optimization problem for computing asset returns given an optimal mean-variance portfolio in the absence of constraints.  We can rearrange formula (7) to yield the formula for the closed form calculation of the optimal portfolio weights in the absence of constraints.

- (9) w = -1 

If we feed Π, δ, and Σ back into the formula (9), we can solve for the weights (w).  If we instead used historical excess returns rather than equilibrium excess returns, the results will be very sensitive to changes in Π.  With the Black-Litterman model, the weight vector is less sensitive to the reverse optimized Π vector. This stability of the optimization process, is one of the strengths of the BlackLitterman model.

Herold (2005) provides insights into how implied returns can be computed in the presence of simple equality constraints such as the budget or full investment (Σw =1) constraint.

The only missing piece is the variance of our estimate of the mean.  Looking back at the reference model, we need Σ π .  Black and Litterman made the simplifying assumption that the structure of the covariance matrix of the estimate is proportional to the covariance of the returns Σ.  They created a parameter, τ, as the constant of proportionality.  Given that assumption, Σ π = τΣ, then the prior distribution is:

- (10) P(A) ~ N(Π, τΣ)

This is the prior distribution for the Black-Litterman model.  It represents our estimate of the mean of the distribution of excess returns.

## Specifying the Views

This section will describe the process of specifying the investors views on the estimated mean excess returns.  We define the combination of the investors views as the conditional distribution.  First, by construction we will require each view to be unique and uncorrelated with the other views.  This will give the conditional distribution the property that the covariance matrix will be diagonal, with all offdiagonal entries equal to 0. We constrain the problem this way in order to improve the stability of the results and to simplify the problem.  Estimating the covariances between views would be even more complicated and error prone than estimating the view variances.  Second, we will require views to be fully invested, either the sum of weights in a view is zero (relative view) or is one (an absolute view). We do not require a view on all assets.  In addition it is actually possible for the views to conflict, the mixing process will merge the views based on the confidence in the views and the confidence in the prior.

We will represent the investors k views on n assets using the following matrices

- P, a k×n matrix of the asset weights within each view.  For a relative view the sum of the weights will be 0, for an absolute view the sum of the weights will be 1. Different authors compute the various weights within the view differently, He and Litterman (1999) and Idzorek (2005) use a market capitalization weighed scheme, whereas Satchell and Scowcroft (2000) use an equal weighted scheme.
- Q, a k×1 matrix of the returns for each view.
- Ω a  k×k matrix of the covariance of the views. Ω is generally diagonal as the views are required to be independent and uncorrelated.  Ω -1  is known as the confidence in the investor's views. The i-th diagonal element of Ω is represented as ω i .

We do not require P to be invertible.  Meucci (2006) describes a method of augmenting the matrices to make the P matrix invertible while not changing the net results.

Ω is symmetric and zero on all non-diagonal elements, but may also be zero on the diagonal if the investor is certain of a view.  This means that Ω may or may not be invertible.  At a practical level we can require that ω &gt; 0 so that Ω is invertible, but we will reformulate the problem so that Ω is not required to be invertible.

As an example of how these matrices would be populated we will examine some investors views.  Our example will have four assets and two views.  First, a relative view in which the investor believes that Asset 1 will outperform Asset 3 by 2% with confidence. ω 1 . Second, an absolute view in which the investor believes that Asset 2 will return 3% with confidence ω 2 .  Note that the investor has no view on Asset 4, and thus it's return should not be directly adjusted.  These views are specified as follows:

<!-- formula-not-decoded -->

Given this specification of the views we can formulate the conditional distribution mean and variance in view space as

<!-- formula-not-decoded -->

and in asset space as

<!-- formula-not-decoded -->

Remember that P may not be invertible, and even if P is invertible [P T Ω -1 P] is probably not invertible, making this expression impossible to evaluate in practice.  Luckily, to work with the Black-Litterman model we don't need to evaluate formula (11).  It is interesting to see how the views are projected into the asset space.

Ω, the variance of the views is inversely related to  the investors confidence in the views, however the basic Black-Litterman model does not provide an intuitive way to quantify this relationship.  It is up to the investor to compute the variance of the views Ω.

There are several ways to calculate Ω.

- Proportional to the variance of the prior
- Use a confidence interval
- Use the variance of residuals in a factor model
- Use Idzorek's method to specify the confidence along the weight dimension

## Proportional to the Variance of the Prior

We can just assume that the variance of the views will be proportional to the variance of the asset returns, just as the variance of the prior distribution is.  Both He and Litterman (1999), and Meucci (2006) use this method, though they use it differently.  He and Litterman (1999) set the variance of the views as follow:

<!-- formula-not-decoded -->

or

<!-- formula-not-decoded -->

This specification of the variance, or uncertainty, of the views essentially equally weights the investor's views and the market equilibrium weights. By including τ in the expression, the final solution becomes independent of τ as well.  This seems to be the most common method used in the literature.

Meucci (2006) doesn't bother with the diagonalization at all, and just sets

<!-- formula-not-decoded -->

He sets c &lt; 1, and one obvious choice for c is τ -1 .We will see later that this form of the variance of the views lends itself to some simplifications of the Black-Litterman formulas.

## Use a Confidence Interval

The investor can actually compute the variance of the view.  This is most easily done by defining a confidence interval around the estimated mean return, e.g. Asset 2 has an estimated 3% mean return with the expectation it is 68% likely to be within the interval (2.0%,3.0%). Knowing that 68% of the normal distribution falls within 1 standard deviation of the mean, allows us to translate this into a variance of (0.010) 2 .

Here we are specifying our uncertainty in the estimate of the mean, we are not specifying the variance of returns about the mean.  This formulation of the variance of the view is consistent with using τ &lt;&lt; 1 because the scale of the uncertainty of the prior will be on the same order as the uncertainty in the view.  For example, the standard deviation above is 1.0%, and given τ ~ 0.025 and a standard deviation of the prior returns of 15%, this would lead to the weight on the view being 6x the weight on the prior. If τ was 1, the views would be weighted 225x more than the weight on the prior.  Understanding the interplay between the selection of τ and the specification of the variance of the views is critical.

## Use the Variance of Residuals from a Factor Model

If the investor is using a factor model to compute the views, they can use the variance of the residuals from the model to drive the variance of the return estimates.  The general expression for a factor model of returns is:

<!-- formula-not-decoded -->

Where

E  r

 is the return of the asset

 i is the factor loading for factor (i)

f i

is the return due to factor (i)



is an independent normally distributed residual

And the general expression for the variance of the return from a factor model is:

<!-- formula-not-decoded -->

B is the factor loading matrix

F is the vector of returns due to the various factors

Given formula (13), and the assumption that ε is independent and normally distributed, then we can compute the variance of ε directly as part of the regression.  While the regression might yield a full

covariance matrix, the mixing model will be more robust if only the diagonal elements are used.

Beach and Orlov (2006) describe their work using GARCH style factor models to generate their views for use with the Black-Litterman model.  They generate the precision of the views using the GARCH models.

## Use Idzorek's Method

Idzorek (2005) describes a method for specifying the confidence in the view in terms of a percentage move of the weights on the interval from 0% confidence to 100% confidence.  We will look at Idzorek's algorithm in the section on extensions.

## The Estimation Model

The original Black-Litterman paper references Theil's Mixed Estimation model rather than a Bayesian estimation model, though we can get similar results from both methodologies.  I chose to start with Theil's model because it is simpler and cleaner. I also work through the Bayesian version of the derivations for completeness.

With either approach, we will be using the reference model to estimate the mean returns, not the distribution of returns.  This is important in understanding the values used for τ and Ω, and for the computations of the variance of the prior and posterior distributions of returns.

Another way to think of the estimation model and the reference model is that while the estimated return is more accurate the variance of the distribution does not change because we have more data.  The prototypical example of this would be to blend the distributions, P(A) ~ N(10%, 20%) and P(B|A) ~ N(12%, 20%).  If we apply Bayes formula in a straightforward fashion, P(A|B) ~ N(11%, 10%). Clearly with financial data we did not really cut the variance of the return distribution in ½ just because we have a slightly better estimate of the mean.

However, if the mean is the random variable, and not the distribution, then our result of P(A|B) ~ N(11%, 10%) makes sense.  By blending these two estimates of the mean, we have an estimate of the mean with much less uncertainty (less variance) than either of the estimates.

## Theil's Mixed Estimation Model

Theil's mixed estimation model was created for the purpose of estimating parameters from a mixture of complete prior data and partial conditional data.  This is a good fit with our problem as it allows us to express views on only a subset of the asset returns, there is no requirement to express views on all of them.  The views can also be expressed on a single asset, or on arbitrary combinations of the assets. The views do not even need be consistent, the estimation model will take each into account based on the investors confidence.

Theil's Mixed Estimation model starts from a linear model for the parameters to be estimated.  We can use formula (2) from our reference model as a starting point.

Our simple linear model is shown below:

- (15) = x  u

Where

-  is the n x 1 vector of CAPM equilibrium returns for the assets.

- x is the n x n matrix I n which are the factor loadings for our model.
-  is the n x 1 vector of unknown means for the asset return process.
- u is a n x n matrix of residuals from the regression where E  u = 0 ;V  u = E  u' u = and Φ is non-singular.

The Black-Litterman model uses a very simple linear model, the expected return for each asset is modeled by a single factor which has a coefficient of 1.  Thus, x , is the identity matrix.  Given that β and u are independent, and x is constant, then we can model the variance of π as:

<!-- formula-not-decoded -->

Which can be simplified to:

- (16) V =

This ties back to formula (3) in the reference model.  The total variance of the estimated return is the sum of the variance of the actual return process plus the variance of the estimate of the mean.  We will come back to this relation again later in the paper.

We will pragmatically compute Σ from historical data for the asset returns.

Next we consider some additional information which we would like to combine with the prior.  This information can be subjective views or can be derived from statistical data.  We will also allow it to be incomplete, meaning that we might not have an estimate for each asset return.

- (17) q = p  v

Where

- q is the k x 1 vector of returns for the views.
- p is the k x n vector mapping the views onto the assets.
-  is the n x 1 vector of unknown means for the asset return process.
- v is a k x k matrix of of residuals from the regression where E  v = 0 ;V  v = E  v' v = and Ω is non-singular.

We can combine the prior and conditional information by writing:

<!-- formula-not-decoded -->

Where the expected value of the residual is 0, and the expected value of the variance of the residual is

<!-- formula-not-decoded -->

We can then apply the generalized least squares procedure, which leads to estimating   as

<!-- formula-not-decoded -->

This can be rewritten without the matrix notation as

<!-- formula-not-decoded -->

For the Black-Litterman model which is a single factor per asset, we can drop x as it is the identity matrix.  If one wanted to use a multi-factor model for the equilibrium, then x would be the equilibrium factor loading matrix.

<!-- formula-not-decoded -->

This new   is the weighted average of the estimates, where the weighting factor is the inverse of the variance of the estimate. It is also the best linear unbiased estimate given the data, and has the property that it minimizes the variance of the residual. Note that given a new   , we also should have an updated expectation for the variance of the residual.

If we were using a factor model for the prior, then we would keep x the factor weightings in the formulas.  This would give us a multi-factor model, where all the factors will be priced into the equilibrium.

We can reformulate our combined relationship in terms of our estimate of   and a new residual  u as

<!-- formula-not-decoded -->

Once again E   u = 0 , so we can derive the expression for the variance of the new residual as:

<!-- formula-not-decoded -->

and the total variance is

<!-- formula-not-decoded -->

We began this section by asserting that the variance of the return process is a known quantity derived from historical estimates.  Improved estimation of the quantity   does not change our estimate of the variance of the return distribution, Σ.  Because of our improved estimate, we do expect that the variance of the estimate (residual) has decreased, thus the total variance has changed.. We can simplify the variance formula (16) to

<!-- formula-not-decoded -->

This is a clearly intuitive result, consistent with the realities of financial time series.  We have combined two estimates of the mean of a distribution to arrive at a better estimate of the mean.  The variance of this estimate has been reduced, but the actual variance of the underlying process has not changed.  Given our uncertain estimate of the process, the total variance of our estimated process has also improved incrementally, but it has the asymptotic limit that it cannot be less than the variance of the actual underlying process.

He and Litterman (1999) adopt this same convention for computing the variance of the posterior distribution.

In the absence of views,formula (21) simplifies to

<!-- formula-not-decoded -->

Which is the variance of the prior distribution of returns.

Appendix A contains a more detailed derivation of formulas (19) and (20).

## A Quick Introduction to Bayes Theory

This section provides a quick overview of the relevant portion of Bayes theory in order to create a common vocabulary which can be used in analyzing the Black-Litterman model from a Bayesian point of view.

Bayes theory states

$$(22) P  A ∣ B = P  B ∣ A  P  A  P  B $$

P(A|B)

The conditional (or joint) probability of A, given B  Also known as the posterior distribution.  We will call this the posterior distribution from here on.

P(B|A)

The conditional probability of B given A.  Also know as the sampling distribution.  We will call this the conditional distribution from here on.

P(A)

The probability of A.  Also known as the prior distribution.  We will call this the prior distribution from here on.

P(B)

The probability of B. Also known as the normalizing constant.

When actually applying this formula and solving for the posterior distribution, the normalizing constant will disappear into the constants of integration so from this point on we will ignore it..

A general problem in using Bayes theory is to identify an intuitive and tractable prior distribution. One of the core assumptions of the Black-Litterman model (and Mean-Variance optimization) is that asset returns are normally distributed.  For that reason we will confine ourselves to the case of normally distributed conditional and prior distributions. Given that the inputs are normal distributions, then it follows that the posterior will also be normally distributed.  When the prior distribution and the posterior have the same structure, the prior is known as a  conjugate prior.  Given interest there is nothing to keep us from building variants of the Black-Litterman model using different distributions, however the normal distribution is generally the most straight forward.

Another core assumption of the Black-Litterman model is that the variance of the prior and the conditional distributions about the actual mean are known, but the actual mean is not known.  This case, known as 'Unknown Mean and Known Variance' is well documented in the Bayesian literature. This matches the model which Theil uses where we have an uncertain estimate of the mean, but know the variance.

We define the significant distributions below:

The prior distribution

<!-- formula-not-decoded -->

where S is the sample variance of the distribution about the mean, with n samples then S/n is the variance of the estimate of x about the mean.

The conditional distribution

<!-- formula-not-decoded -->

Ω is the uncertainty in the estimate μ of the mean, it is not the variance of the distribution about the mean.

Then the posterior distribution is specified by

© Copyright 2009, Jay Walters                                                                                                              12

<!-- formula-not-decoded -->

The variance term in (25) is the variance of the estimated mean about the actual mean.

In Bayesian statistics the inverse of the variance is known as the precision.  We can describe the posterior mean as the weighted mean of the prior and conditional means, where the weighting factor is the respective precision.  Further, the posterior precision is the sum of the prior and conditional precision. Formula (25) requires that the precisions of the prior and conditional both be non-infinite, and that the sum is non-zero.  Infinite precision corresponds to a variance of 0, or absolute confidence. Zero precision corresponds to infinite variance, or total uncertainty.

A full derivation of formula (25).using the PDF based Bayesian approach is shown in Appendix B.

As a first check on the formulas we can test the boundary conditions to see if they agree with our intuition.  If we examine formula (25) in the absence of a conditional distribution, it should collapse into the prior distribution.

- ~ N([nS -1 x][ nS -1 ] -1 ,(nS -1 ) -1 )
- (26) ~ N(x,S/n)

As we can see in formula (26), it does indeed collapse to the prior distribution.  Another important scenario is the case of 100% certainty of the conditional distribution, where S, or some portion of it is 0, and thus S is not invertible. We can transform the returns and variance from formula (25) into a form which is more easy to work with in the 100% certainty case.

- (27) P(A|B) ~ N(x + (S/n)[Ω + S / n] -1 [μ - x],[(S/n) - (S/n)(Ω + S/n) -1 (S/n)])

This transformation relies on the result that (A -1  + B -1 ) -1  = A - A(A+B) -1 A.  It is easy to see that when S is 0 (100% confidence in the views) then the posterior variance will be 0.  If Ω is positive infinity (the confidence in the views is 0%) then the posterior variance will be (S/n).

We will revisit equations (25) and (27) later in this paper where we transform these basic equations into the various parts of the Black-Litterman model. Appendices C and D contain derivations of the alternate  Black-Litterman formulas from the standard form, analogous to the transformation from (25) to (27).

## Using Bayes Theorem for the Estimation Model

One of the major assumptions made by the Black-Litterman model is that the covariance of the estimated mean is proportional to the covariance of the actual returns.  The parameter τ will serve as the constant of proportionality.  It takes the place of 1/n in formula (23). The new prior is:

- (28) P(A) ~ N(Π, τS)

This is the prior distribution for the Black-Litterman model.

We can now apply Bayes theory to the problem of blending the prior and conditional distributions to create a new posterior distribution of the asset returns. Given equations (25), (28) and (11) we can apply Bayes Theorem and derive our formula for the posterior distribution of asset returns.

Substituting (28) and (11) into (25) we have the following distribution

- (29) P(A|B) ~ N([(τΣ) -1  Π + P T Ω -1 Q][(τΣ) -1  + P T Ω -1 P] -1 ,((τΣ) -1  + P T Ω -1 P) -1 ).

This is sometimes referred to as the Black-Litterman master formula. A complete derivation of the formula is shown in Appendix B.  An alternate representation of the same formula for the mean returns   and covariance (M) is

- (30)  = P T [ P  P T ] -1 [ Q -P ]
- (31) M = -1  P T  -1 P  -1

The derivation of formula (30) is shown in Appendix D.  Remember that M, the posterior variance, is the variance of the posterior mean estimate about the actual mean.  It is the uncertainty in the posterior mean estimate, and is not the variance of the returns.  In order to compute the variance of the returns so that we can use it in a mean-variance optimizer we need to apply formula (0).  This is mentioned in He and Litterman (1999) but not in any of the other papers.

- (32) Σ p =  Σ + M

Substituting the posterior variance from (31) we get

<!-- formula-not-decoded -->

In the absence of views this reduces to

- (33) Σ p = Σ + (τΣ) = (1 + τ)Σ

Thus when applying the Black-Litterman model in the absence of views the variance of the estimated returns will be greater than the prior distribution variance.  We see the impact of this formula in the results shown in He and Litterman (1999).  In their results, the investor's weights sum to less than 1 if they have no views. 3   Idzorek (2005) and most other authors do not compute a new posterior variance, but instead use the known input variance of the returns about the mean.  Several of the authors set τ = 1 along with using the variance of returns. We will consider these different reference models in a later section.

Once we dig into the topic a little more we realize that if we have only partial views, views on some assets, then by using a posterior estimate of the variance we will tilt the posterior weights towards assets with lower variance (higher precision of the estimated mean) and away from assets with higher variance (lower precision of the estimated mean). Thus the existence of the views and the updated covariance will tilt the optimizer towards using or not using those assets.  This tilt will not be very large if we are working with a small value of τ, but it will be measurable.

Since we are building the covariance matrix, Σ, from historical data we can compute τ from the number of samples.  We can also estimate τ based on our confidence in the prior distribution. Note that both of these techniques provide some intuition for selecting a value of τ which is closer to 0 than to 1.  Black and Litterman (1992), He and Litterman (1999) and Idzorek (2005) all indicate that in their calculations they used small values of τ, on the order of 0.025 - 0.050.  Satchell and Scowcroft (2000) state that many investors use a τ around 1 which does not seem to have any intuitive connection here.

We can check our results by seeing if the results match our intuition at the boundary conditions.

Given formula (30) it is easy to let Ω → 0 showing that the return under 100% certainty of the views is

- (34)  = P T [ P  P T ] -1 [ Q -P ]

Thus under 100% certainty of the views, the estimated return is insensitive to the value of τ used.

3 This is shown in table 4 and mentioned on page 11 of He and Litterman (1999).

Furthermore, if P is invertible which means that it we have also offered a view on every asset, then

<!-- formula-not-decoded -->

 = 1

If the investor is not sure about their views, so Ω → ∞, then formula (30) reduces to

<!-- formula-not-decoded -->

Finding an analytically tractable way to express and compute the posterior variance under 100% certainty is a challenging problem. Formula (25) above works only if (P T Ω -1 P) is invertible which is not usually the case because the posterior variance in asset space is also not usually tractable.

The alternate formula for the posterior variance derived from (27) is

<!-- formula-not-decoded -->

If  Ω → 0 (total confidence in views, and every asset is in at least one view) then formula (35) can be reduced to M = 0.  If on the other hand the investor is not confident in their views, Ω → ∞, then formula (35) can be reduced to M =  τΣ.

[Meucci, 2005] describes the transformation from (27) to (35), but does not show the full derivation. I have included that derivation in Appendix B.

## Calibrating τ

This section will discuss some empirical ways to select and calibrate the value of τ.

The first method to calibrate τ relies on falling back to basic statistics.  When estimating the mean of a distribution the uncertainty (variance) of the mean estimate will be proportional to the number of samples.  Given that we are estimating the covariance matrix from historical data, then

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- T The number of samples
- k The number of assets

There are other estimators, but usually, the first definition above is used.  Given that we usually aim for a number of samples around 60 (5 years of monthly samples) then τ is on the order of 0.02.  This is consistent with several of the papers which indicate they used values of τ on the range (0.025, 0.05). This is probably also consistent with the model to compute the variance of the distribution, Σ.

We could instead calibrate τ to the amount invested in the risk free asset given the prior distribution. Here we see that the portfolio invested in risky assets given the prior views will be

<!-- formula-not-decoded -->

Thus the weights allocated to the assets are smaller by [1/(1+τ)] than the CAPM market weights.  This is because our Bayesian investor is uncertain in their estimate of the prior, and they do not want to be 100% invested in risky assets.

## The Alternative Reference Model

This section will discuss the most common alternative reference model used with the Black-Litterman estimation model.

The most common alternative reference model is the one used in Satchell and Scowcroft (2000), and in the work of Meucci.

<!-- formula-not-decoded -->

In this reference model, μ is normally distributed with variance Σ.  We estimate μ, but the mean itself, μ , is not considered a random variable.  This is commonly described as having a τ = 1, but more precisely we have eliminated τ as a parameter.  In this model Ω becomes the covariance of the views around the investor's estimate of the mean return, just as Σ is the covariance of the prior about it's mean.  Given these specifications for the covariances of the prior and conditional, it is infeasible to have an updated covariance for the posterior.  For example, it would require that the covariance of the posterior is ½ the covariance of the prior and conditional if they had equal covariances.  This conflicts with our earlier statements that higher precision in our estimate of the mean return doesn't cause the covariance of the return distribution to shrink by the same amount.

The primary artifacts of this new reference model are, first τ is non-existant, and second, the investor's portfolio weights in the absence of views equal the CAPM portfolio weights.  Finally at implementation time there is no need or use of formulas (31) or (32).

Note that none of the authors prior to Meucci (2008) except for Black and Litterman (1992), and He and Litterman (1999) make any mention of the details of the Black-Litterman reference model, or of the different reference model used by most authors.  It is unclear to this author why this has occurred.

In the Black-Litterman reference model, the updated posterior variance of the mean estimate will be lower than either the prior or conditional variance of the mean estimate, indicating that the addition of more information will reduce the uncertainty of the model.  The variance of the returns from formula (32) will never be less than the prior variance of returns.  This matches our intuition as adding more information should reduce the uncertainty of the estimates. Given that there is some uncertainty in this value (M), then formula (32) provides a better estimator of the variance of returns than the prior variance of returns.

## The Impact of τ

The meaning and impact of the parameter τ causes a great deal of confusion for many users of the Black-Litterman model.  In the literature we appear to see authors divided into two groups over τ.  In reality, τ is not the significant difference, the reference model is the difference and the author's specification of τ just an artifact of the reference model they use.

The first group thinks τ should be a small number on the order of 0.025-0.05, and includes He and Litterman (1999), Black and Litterman (1992) and Idzorek(2004).  The second group thinks τ should be near 1, or eliminates it from the model, and includes Satchell and Scowcroft (2000), Meucci (2005) and others.

A better division of the authors has to do with the reference model.  The Goldman Sachs papers, He and Litterman (1999) and Black and Litterman (1992) use the Black-Litterman reference model with τ. All the other authors use the alternative reference model described above, and either eliminate τ (Meucci), set it to 1 (Satchell and Scowcroft, or calibrate the model to it (Idzorek).  Satchell and

Scowcroft (2000) describe a model with a stochastic τ, but this is really stochastic variance of returns.

Given the Black-Litterman reference model we can still perform an exercise to understand the impact of τ on the results.  We will start with the expression for Ω similar to the one used by He and Litterman (1999).  Rather than using only the diagonal, we will retain the entire structure of the covariance matrix to make the math simpler and more clear.

<!-- formula-not-decoded -->

We can substitute this into formula (30) as

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Clearly using formula (36) is just a simplification and does not do justice to investors views, but we can still see that setting Ω proportional to τ, will eliminate τ  from the final formula for   .  In the general form if we formulate Ω as

<!-- formula-not-decoded -->

Then we can rewrite formula (37) as

<!-- formula-not-decoded -->

We can see a similar result if we substitute formula (36) into formula (35).

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Note that τ is not eliminated from formula (40). We can also observe that if τ is on the order of 1 and we were to use formula (32) that the uncertainty in the estimate of the mean would be a significant fraction of the variance of the returns.  With the alternative reference model, no posterior variance calculations are performed and the mixing is weighted by the variance of returns.

In both cases, our choice for Ω has evenly weighted the prior and conditional distributions in the estimation of the posterior distribution.  This matches our intuition when we consider we have blended two inputs, for both of which we have the same level of uncertainty.  The posterior distribution will be the average of the two distributions.

If we instead solve for the more useful general case of Ω =  αP(τΣ)P T   where α ≥ 0, substituting into (30) and following the same logic as used to derive (40) we get

<!-- formula-not-decoded -->

This parameterization of the uncertainty is specified in Meucci (2005) and it allows us an option between using the same uncertainty for the prior and views, and having to specify a separate and unique uncertainty for each view.  Given that we are essentially multiplying the prior covariance matrix by a constant this parameterization of the uncertainty of the views does not have a negative impact on the stability of the results.

Note that this specification of the uncertainty in the views changes the assumption from the views being uncorrelated, to the views having the same correlations as the prior returns.

In summary, if the investor uses the alternative reference model and makes Ω proportional to τΣ, then they need only calibrate the constant of proportionality, α, which indicates their relative confidence in their views versus the equilibrium.  If they use the Black-Litterman reference model and set Ω proportional to τΣ, then return estimate will not depend on the value of τ, but the posterior covariance of returns will depend on the proper calibration of τ.

## An Asset Allocation Process

The Black-Litterman model is just one part of an asset allocation process.  Bevan and Winkelmann (1998) document the asset allocation process they use in the Fixed Income Group at Goldman Sachs. At a minimum. a Black-Litterman oriented investment process would have the following steps:

- Determine which assets constitute the market
- Compute the historical covariance matrix for the assets
- Determine the market capitalization for each asset class.
- Use reverse optimization to compute the CAPM equilibrium returns for the assets
- Specify views on the market
- Blend the CAPM equilibrium returns with the views using the Black-Litterman model
- Feed the estimates (estimated returns, covariances) generated by the Black-Litterman model into a portfolio optimizer.
- Select the efficient portfolio which matches the investors risk preferences

A further discussion of each step is provided below.

The first step is to determine the scope of the market.  For an asset allocation exercise this would be identifying the individual asset classes to be considered.  For each asset class the weight of the asset class in the market portfolio is required.  Then a suitable proxy return series for the excess returns of the asset class is required.  Between these two requirements it can be very difficult to integrate illiquid

asset classes such as private equity or real estate into the model.  Furthermore, separating public real estate holdings from equity holdings (e.g. REITS in the S&amp;P 500 index) may also be required.  Idzorek (2006) provides an example of the analysis required to include commodities as an asset class.

Once the proxy return series have been identified, and returns in excess of the risk free rate have been calculated, then a covariance matrix can be calculated.  Typically the covariance matrix is calculated from the highest frequency data available, e.g. daily, and then scaled up to the appropriate time frame. Investor's often use an exponential weighting scheme to provide increased weights to more recent data and less to older data.  Other filtering (Random Matrix Theory) or shrinkage methods could also be used in an attempt to impart additional stability to the process.

Now we can run a reverse optimization on the market portfolio to compute the equilibrium excess returns for each asset class.  Part of this step includes computing a δ value for the market portfolio. This can be calculated from the return and standard deviation of the market portfolio.  Bevan and Winkelmann (1998) discuss the use of an expected Sharpe Ratio target for the calibration of δ.  For their international fixed income investments they used an expect Sharpe Ratio of 1.0 for the market. The investor then needs to calibrate τ in some manner.  This value is usually on the order of 0.025 ~ 0.050.

At this point almost all of the machinery is in place.  The investor needs to specify views on the market. These views can impact one or more assets, in any combination.  The views can be consistent, or they can conflict.  An example of conflicting views would be merging opinions from multiple analysts, where they may not all agree.  The investor needs to specify the assets involved in each view, the absolute or relative return of the view, and their uncertainty in the return for the view consistent with their reference model and measured by one of the methods discussed previously.

Appendix E shows the process of cranking through formulas (30), (35) and (32) to compute the new posterior estimate of the returns and the covariance of the posterior returns.  These values will be the inputs to some type of optimizer, a mean-variance optimizer being the most common.  If the user generates the optimal portfolios for a series of returns, then they can plot an efficient frontier/

## Results

This section of the document will step through a comparison of the results of the various authors.  The java programs used to compute these results are all available as part of the akutan open source finance project at sourceforge.net.  All of the mathematical functions were built using the Colt open source numerics library for Java.  Any small differences between my results and the authors reported results are most likely the result of rounding of inputs and/or results.

When reporting results most authors have just reported the portfolio weights from an unconstrained optimization using the posterior mean and variance.  Given that the vector Π is the excess return vector, then we do not need a budget constraint (Σw i = 1) as we can safely assume any 'missing' weight is invested in the risk free asset which has expected return 0 and variance 0.  This calculation comes from formula (9).

<!-- formula-not-decoded -->

As a first test of our algorithm we verify that when the investor has no views that the weights are correct, substituting formula (33) into (9) we get

<!-- formula-not-decoded -->

- (42) wnv = w/(1+τ)

Given this result, it is clear that the output weights with no views will be impacted by the choice of τ when the Black-Litterman reference model is used.  He and Litterman (1999) indicate that if our investor is a Bayesian, then they will not be certain of the prior distribution and thus would not be fully invested in the risky portfolio at the start.  This is consistent with formula (42).

## Matching the Results of He and Litterman

First we will consider the results shown in He and Litterman (1999).  These results are the easiest to reproduce and they seem to stay close to the model described in the original Black and Litterman (1992) paper.  As Robert Litterman co-authored both this paper and the original paper, it makes sense they would be consistent.

He and Litterman (1999) set

- (43) Ω =  diag(P T (τΣ)P)

This essentially makes the uncertainty of the views equivalent to the uncertainty of the equilibrium estimates.  They select a small value for τ (0.05), and they use the Black-Litterman reference model and the updated posterior variance of returns as calculated in formulas (35) and (32).

Table 1 - These results correspond to Table 7 in [He and Litterman, 1999].

| Asset     |    P 0 |    P 1 | μ    | w eq /(1+τ)   | w*    | w* - w eq /(1+τ)   |
|-----------|--------|--------|------|---------------|-------|--------------------|
| Australia |  0     |  0     | 4.3  | 16.4          | 1.5%  | .0%                |
| Canada    |  0     |  1     | 8.9  | 2.1%          | 53.9% | 51.8%              |
| France    | -0.295 |  0     | 9.3  | 5.0%          | -.5%  | -5.4%              |
| Germany   |  1     |  0     | 10.6 | 5.2%          | 23.6% | 18.4%              |
| Japan     |  0     |  0     | 4.6  | 11.0%         | 11.0% | .0%                |
| UK        | -0.705 |  0     | 6.9  | 11.8%         | -1.1% | -13.0%             |
| USA       |  0     | -1     | 7.1  | 58.6%         | 6.8%  | -51.8%             |
| q         |  5     |  4     |      |               |       |                    |
| ω/τ       |  0.043 |  0.017 |      |               |       |                    |
| λ         |  0.193 |  0.544 |      |               |       |                    |

Table 1 contains results computed using the akutan implementation of Black-Litterman and the input data for the equilibrium case and the investor's views from He and Litterman (1999).  The values shown for w* exactly match the values shown in their paper.

## Matching the Results of Idzorek

This section of the document describes the efforts to reproduce the results of Idzorek (2005).  In trying

to match Idzorek's results I found that he used the alternative reference model. which leaves Σ, the known variance of the returns from the prior distribution, as the variance of the posterior returms.  This is a significant difference from the algorithm used in He and Litterman (1999), but in the end given that Idzorek used a small value of τ, the differences amounted to approximately 50 basis points per asset. Tables 2 and 3 below illustrate computed results with the data from his paper and how the results differ between the two versions of the model.

Table 2 contains results generated using the data from Idzorek (2005) and  the Black-Litterman model as described by He and Litterman (1999).  Table 3 shows the same results as generated by the alternative reference model variant of the algorithm.  This alternative model variant appears to be the method used by Idzorek.

Table 2 - He and Litterman version of Black-Litterman Model with Idzorek data (Corresponds with data in Idzorek's Table 6).

| Asset Class   |    μ | w eq   | w*     | Black-Litterman Reference Model   |   Idzorek's Results |
|---------------|------|--------|--------|-----------------------------------|---------------------|
| US Bonds      | 0.07 | 18.87% | 28.96% | 10.09%                            |               10.54 |
| Intl Bonds    | 0.5  | 25.49% | 15.41% | -10.09%                           |              -10.54 |
| US LG         | 6.5  | 11.80% | 9.27%  | -2.52%                            |               -2.73 |
| US LV         | 4.33 | 11.80% | 14.32% | 2.52%                             |               -2.73 |
| US SG         | 7.55 | 1.31%  | 1.03%  | -.28%                             |               -0.3  |
| US SV         | 3.94 | 1.31%  | 1.59%  | .28%                              |                0.3  |
| Intl Dev      | 4.94 | 23.59% | 27.74% | 4.15%                             |                3.63 |
| Intl Emg      | 6.84 | 3.40%  | 3.40%  | .0%                               |                0    |

Note that the results in Table 2 are close, but for several of the assets the difference is about 50 basis points. The values shown in Table 3 are within 4 basis points, essentially matching the results reported by Idzorek.

Table 3 - Alternative Reference Model version of the Black-Litterman Model with Idzorek data (Corresponds with data in Idzorek's Table 6).

| Country    |    μ | w eq   | w      | Alternative Reference Model   |   Idzorek's Results |
|------------|------|--------|--------|-------------------------------|---------------------|
| US Bonds   | 0.07 | 19.34% | 29.89% | 10.55%                        |               10.54 |
| Intl Bonds | 0.5  | 26.13% | 15.58% | -10.55%                       |              -10.54 |
| US LG      | 6.5  | 12.09% | 9.37%  | -2.72%                        |               -2.73 |
| US LV      | 4.33 | 12.09% | 14.81% | 2.72%                         |               -2.73 |
| US SG      | 7.55 | 1.34%  | 1.04%  | -.30%                         |               -0.3  |
| US SV      | 3.94 | 1.34%  | 1.64%  | .30%                          |                0.3  |
| Intl Dev   | 4.94 | 24.18% | 27.77% | 3.59%                         |                3.63 |
| Intl Emg   | 6.84 | 3.49%  | 3.49%  | .0%                           |                0    |

## On Mankert's Sampling Theoretic Analysis

Mankert (2006) derives the Black-Litterman 'master formula' using a Sampling Theory approach which yields τ as a ratio of the confidence in the prior to the confidence in the sampling distribution.  She also provides a full derivation of formula (30) from formula (29).

Her derivation is valid for the the Alternative Reference Model, which is the model most used in the literature.  Further, many authors set Ω is proportional to P(Σ)P T  which is consistent with her work.  We will show that her thesis holds for the alternative reference model, but does not for the Black-Litterman reference model.

Given the derivation of the posterior distribution created by the mixing of a normally distributed statistical prior and a subjective conditional shown in Appendix A, we can by replacing the subject conditional with a statistical conditional distribution arrive at formula (25) by the same logic.

Given

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

then

<!-- formula-not-decoded -->

Next we want to attempt to move the (m) terms out of each term so we can eliminate them yielding:

<!-- formula-not-decoded -->

In the mean term the m's cancel out and we see the formula Mankert used to support her thesis

<!-- formula-not-decoded -->

Thus if we set Σ = S p and Ω = S c then we can let τ = m/n, the ratio of uncertainty in the views to the uncertainty in the prior.  For the alternative reference model, her approach is valid.

However in the posterior variance of the estimate an extra m term remains, this makes the covariance term

<!-- formula-not-decoded -->

This does not line up with formula (32) as we would expect, given the substitutions in the paragraph above,  Her approach is not consistent with the Black-Litterman reference model.

## Additional Work

This section provides a brief discussion of efforts to reproduce results from some of the major research papers on the Black-Litterman model.

Of the major papers on the Black-Litterman model, there are two which would be very useful to reproduce, Satchell and Scowcroft (2000) and Black and Litterman (1992).  Satchell and Scowcroft (2000) does not provide enough data in their paper to reproduce their results.  They have several examples, one with 11 countries equity returns plus currency returns, and one with fifteen countries. They don't provide the covariance matrix for either example, and so their analysis cannot be reproduced.  It would be interesting to confirm that they use the alternative reference model by reproducing their results.

Black and Litterman (1992) do provide what seems to be all the inputs to their analysis, however they chose a non-trivial example including partially hedged equity and bond returns.  This requires the application of some constraints to the reverse optimization process which I have been unable to formulate as of this time.  I plan on continuing this work with the goal of verifying the details of the Black-Litterman implementation used in Black and Litterman (1992).

## Extensions to the Black-Litterman Model

In this section I will cover the extensions to the Black-Litterman model proposed in Idzorek (2005), Fusai and Meucci (2003) and Krishnan and Mains (2006).

Idzorek (2005) presents a means to calibrate the confidence or variance of the investors views in a simple and straightforward method.  Fusai and Meucci (2003) propose a way to measure how consistent a posterior estimate of the mean is with regards to the prior, or some other estimate.  Braga and Natale (2007) describe how to use Tracking Error to measure the distance from the equilibirum to the posterior portfolio.  Krishnan and Mains (2006) present a method to incorporate additional factors into the model.

## Idzorek's Extension

Idzorek's apparent goal was to reduce the complexity of the Black-Litterman model for nonquantitative investors.  He achieves this by allowing the investor  to specify the investors confidence in the views as a percentage (0-100%) where the confidence measures the change in weight of the posterior from the prior estimate (0%) to the conditional estimate (100%).  This linear relation is shown below

<!-- formula-not-decoded -->

w100 is the weight of the asset under 100% certainty in the view wmkt is the weight of the asset under no views

w is the weight of the asset under the specified view.

He provides a method to back out the value of ω required to generate the proper tilt (change in weights from prior to posterior) for each view.  These values are then combined to form Ω, and the model is used to compute posterior estimates.  A side effect of this method is that  it is insensitive to the choice of τ.

In his paper he discusses solving for ω using a least squares method.  We can actually solve this analytically.  The next section will provide a derivation of the formulas required for this solution.

First we will use the following form of the uncertainty of the views

<!-- formula-not-decoded -->

α, the coefficient of uncertainty, is a scalar quantity in the interval [0, ∞]. When the investor is 100% confident in their views, then α will be 0, and when they are totally uncertain then α will be ∞. Note that formula (46) is exact, it is identical to formula (43) the Ω used by He and Litterman (1999) because it is a 1x1 matrix.  This allows us to find a closed form solution to the problem of Ω  for Idzorek's confidence.

First we substitute formula (41)

<!-- formula-not-decoded -->

into formula (9).

<!-- formula-not-decoded -->

Which yields

<!-- formula-not-decoded -->

Now we can solve formula (47) at the boundary conditions for α.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

And recombining some of the terms in (47) we arrive at

<!-- formula-not-decoded -->

Substituting w mk and w 100 back into (48) we get

<!-- formula-not-decoded -->

And comparing the above with formula (45)

<!-- formula-not-decoded -->

We see that

<!-- formula-not-decoded -->

And if we solve for α

- (49) = 1 -confidence / confidence

Using formulas (49) and (46) the investor can easily calculate the value of ω for each view, and then roll them up into a single Ω matrix.  To check the results for each view, we then solve for the posterior estimated returns using formula (30) and plug them back into formula (45).  Note that when the investor applies all their views at once, the interaction amongst the views will pull the posterior away from the results generated when the views were taken one at a time.

Idzorek's method greatly simplifies the investor's process of specifying the uncertainty in the views when the investor does not have a quantitative model driving the process.  In addition, this model does not add meaningful complexity to the process.

## An Example of Idzorek's Extension

Idzorek describes the steps required to implement his extension in his paper, but does not provide a worked example.  In this section I will work through his example from where he leaves off in the paper.

Idzorek's example includes 3 views:

- International Dev Equity will have absolute excess return of 5.25%, Confidence 25.0%
- International Bonds will outperform US bonds by 25bps, Confidence 50.0%
- US Growth Equity will outperform US Value Equity by 2%, Confidence 65.0%

In his paper Idzorek defines the steps in his method which include calculations of w 100 and then the calculation of ω for each view given the desired change in the weights.  From the previous section, we can see that we only need to take the investor's confidence for each view, plug it into formula (49) and compute the value of alpha.  Then we plug α, P and Σ into formula (46) and compute the value of ω for each view.  At this point we can assemble our Ω matrix and proceed to solve for the posterior returns using formula (29) or (30).

In working the example, I will show the results for each view including the w mkt and w 100 in order to make the workings of the extension more transparent.  Tables 4, 5 and 6 below each show the results for a single view.

Table 4 - Calibrated Results for View 1

| Asset           |          ω | w mkt   | w*     | w 100%   | Implied Confidence   |
|-----------------|------------|---------|--------|----------|----------------------|
| Intl Dev Equity | 0.00212663 | 24.18%  | 25.46% | 29.28%   | 25.00%               |

Table 5 - Calibrated Results for View 2

| Asset      |          ω | w mkt   | w*     | w 100%   | Implied Confidence   |
|------------|------------|---------|--------|----------|----------------------|
| US Bonds   | 0.00014065 | 19.34%  | 29.06% | 38.78%   | 50.00%               |
| Intl Bonds | 0.00014065 | 26.13%  | 16.41% | 6.69%    | 50.00%               |

Table 6 - Calibrated Results for View 3

| Asset   |           ω | w mkt   | w*     | w 100%   | Implied Confidence   |
|---------|-------------|---------|--------|----------|----------------------|
| US LG   | 0.000466108 | 12.09%  | 9.49%  | 8.09%    | 65.00%               |
| US LV   | 0.000466108 | 12.09%  | 14.69% | 16.09%   | 65.00%               |
| US SG   | 0.000466108 | 1.34%   | 1.05%  | .90%     | 65.00%               |
| US SV   | 0.000466108 | 1.34%   | 1.63%  | 1.78%    | 65.00%               |

Then we use the freshly computed values for the Ω matrix with all views specified together and arrive at the following final result shown in Table 7 blending all 3 views together.

Table 7 - Final Results for Idzorek's Confidence Extension Example

| Asset      |   View 1 |   View 2 |   View 3 |   µ |    σ | w mkt   | Posterior Weight   | change   |
|------------|----------|----------|----------|-----|------|---------|--------------------|----------|
| US Bonds   |        0 |       -1 |      0   | 0.1 |  3.2 | 19.3%   | 29.6%              | 10.3%    |
| Intl Bonds |        0 |        1 |      0   | 0.5 |  8.5 | 26.1%   | 15.8%              | 10.3%    |
| US LG      |        0 |        0 |      0.9 | 6.3 | 24.5 | 12.1%   | 8.9%               | 3.2%     |
| US LV      |        0 |        0 |     -0.9 | 4.2 | 17.2 | 12.1%   | 15.2%              | 3.2%     |
| US SG      |        0 |        0 |      0.1 | 7.3 | 32   | 1.3%    | 1.0%               | -.4%     |
| US SV      |        0 |        0 |     -0.1 | 3.8 | 17.9 | 1.3%    | 1.7%               | .4%      |

| Asset      | View 1   | View 2   | View 3   | µ   | σ    | w mkt   | Posterior Weight   | change   |
|------------|----------|----------|----------|-----|------|---------|--------------------|----------|
| Intl Dev   | 1.0      | 0.0 0.0  | 4.8      |     | 16.8 | 24.2%   | 26.0%              | 1.8%     |
| Intl Emg   | 0.0      | 0.0      | 0.0      | 6.6 | 28.3 | 3.5%    | 3.5%               | -.0%     |
| Total      |          |          |          |     |      |         | 101.8%             |          |
| Return     | 5.2      | .2       | 2.0      |     |      |         |                    |          |
| Omega/ tau | .08507   | .00563   | .01864   |     |      |         |                    |          |
| Lambda     | .002     | -.006    | -.002    |     |      |         |                    |          |

## Measuring the Impact of the Views

This section will discuss several methods used in the literature to measure the impact of the views on the posterior distribution.  In general we can divide these measures into two groups.  The first group allows us to test the hypothesis that the views or posterior contradict the prior.  The second group allows us to measure a distance or information content between the prior and posterior.

Theil (1971), and Fusai and Meucci (2003) describe measures that are designed to allow a hypothesis test to ensure the views or the posterior does not contradict the prior estimates.  Theil (1971) describes a method of performing a hypothesis test to verify that the views are compatibile with the prior.  We will extend that work to measure compatibility of the posterior and the prior.  Fusai and Meucci (2003) describe a method for testing the compatibility of the posterior and prior when using the alternative reference model.

He and Litterman (1999), and Braga and Natale (2007) describe measures which can be used to measure the distance between two distributions, or the amount of tilt between the prior and the posterior.  These measures don't lend themselves to hypothesis testing, but they can potentially be used as constraints on the optimization process.  He and Litterman (1999) define a metric, Λ, which measures the tilt induced in the posterior by each view.  Braga and Natale (2007) use Tracking Error Volatility (TEV) to measure the distance from the prior to the posterior.  We will also introduce the concept of relative entropy from information theory, and use the Kullback-Leibler distance 4  to measure the relative entropy between the prior and the posterior.

## Theil's Measure of Compatibility Between the Views and the Prior

Theil (1971) describes this as testing the compatibility of the views with the prior information.  Given the linear mixed estimation model, we have the prior (15) and the conditional (17).

- (15) = x  u
- (17) q = p  v

The mixed estimation model defines u as a random vector with mean 0 and covariance τΣ, and v as a

4 It is not really a true distance as it is not symmetric, but we will refer to it as a distance in this paper.

random vector with mean 0 and covariance Ω.

The approach we will take is very similar to the approach taken when analyzing a prediction from a linear regression.

We can define an estimator for β, we will call this estimator   , computed only from the information in the views.  We can measure the estimation error between the prior and the views as:

<!-- formula-not-decoded -->

The vector ζ has mean 0 and variance V(ζ).  We will form our hypothesis test using the formulation

<!-- formula-not-decoded -->

The quantity, ξ, is known as the Mahalanobis distance (multi-dimensional analog of the z-score) and is distributed as χ 2 (n).  In order to use this form we need to solve for the E(ζ) and V(ζ).

If we consider only the information in the views, the estimator of β is:

<!-- formula-not-decoded -->

Note that since P is not required to be a matrix of full rank that we might not be able to evaluate this formula as written.  We work in return space here (as opposed to view space) as it seems more natural. Later on we will transform the formula into view space to make it computable.

We then substitute the new estimator into the formula (50) and eliminate x as it is the identity matrix in the Black-Litterman application of mixed-estimation.

<!-- formula-not-decoded -->

Next we substitute formula (17) for Q.

<!-- formula-not-decoded -->

Give our estimator, we want to find the variance of the estimator.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

But E (vu) = 0 so we can eliminate the cross term, and simplify the formula.

<!-- formula-not-decoded -->

The last step is to take the expectation of formula (52).  At the same time we will substitute the prior estimate (Π) for β.

<!-- formula-not-decoded -->

Now substitute the various values into (51) as follows

<!-- formula-not-decoded -->

Unfortunately, under the usual circumstances we cannot compute ξ.  Because P does not need to

<!-- formula-not-decoded -->

contain a view on every asset, several of the terms are not always computable as written. However, we can easily convert it to view space by multiplying by P and P T .

<!-- formula-not-decoded -->

This new test statistic statistic, ξ, in formula (53) is distributed as χ 2 (q) where q is the number of views.

We can use this test statistic to determine if our views are consistent with the prior by means of a standard confidence test.

<!-- formula-not-decoded -->

Where F(ξ) is the CDF of χ 2 (q) distribution.

We can also compute the sensitivities of this measure to the views using the chain rule.

<!-- formula-not-decoded -->

Substituting the various terms

<!-- formula-not-decoded -->

Where f(ξ) is the PDF of the χ 2 (q) distribution.

## Fusai and Meucci's Measure of Consistency

Next we will look at the work of Fusai and Meucci (2003).  In their paper they present a way to quantify the statistical difference between the posterior return estimates and the prior estimates.  This provides a way to calibrate the uncertainty of the views and ensure that the posterior estimates are not extreme when viewed in the context of the prior equilibrium estimates.

In their paper they use the Alternative Reference Model.  Their measure is analagous to Theil's Measure of Compatibility, but because the alternative reference model uses the prior variance of returns for the posterior they do not need any derivation of the variance.  We can apply a variant of their measure to the Black-Litterman Reference Model as well.

They propose the use of the Mahalanobis distance of the posterior returns from the prior returns. I include τ here to match the Black-Litterman reference model, but their work does not include τ as they use the Alternative Reference Model.

<!-- formula-not-decoded -->

It is essentially measuring the distance from the prior, μ, to the estimated returns, μ BL , normalized by the uncertainty in the estimate.  We use the covariance matrix of the prior distribution as the uncertainty.  The Mahalanobis distance is distributed as a chi-square distribution with n degrees of freedom (n is the number of assets), and thus allows us to use it in a hypothesis test.  Thus the probability of this event occurring can be computed as:

<!-- formula-not-decoded -->

Where F(M(q)) is the CDF of the chi square distribution of M(q) with n degrees of freedom.

Finally, in order to identify which views contribute most highly to the distance away from the equilibrium, we can also compute sensitivities of the probability to each view.  We use the chain rule to compute the partial derivatives

<!-- formula-not-decoded -->

Where f(M) is the PDF of the chi square distribution with n degrees of freedom for M(q).

They work an example in their paper which results in an initial probability of 94% that the posterior is consistent with the prior.  They specify that their investor desires this probability to be no less than 95% (a commonly used confidence level in hypothesis testing), and thus they would adjust their views to bring the probability in line.  Given that they also compute sensitivities, their investor can identify which views are providing the largest marginal increase in their measure and they investor can then adjust these views.  These sensitivities are especially useful since some views may actually be pulling the posterior towards the prior, and the investor could strengthen these views, or weaken views which pull the posterior away from the prior.  This last point may seem non-intuitive.  Given that the views are indirectly coupled by the covariance matrix, one would expect that the views only push the posterior distribution away from the prior.  However, because the views can be conflicting, either directly or via the correlations, any individual view can have a net impact pushing the posterior closer to the prior, or pushing it further away.

They propose to use their measure in an iterative method to ensure that the posterior is consistent with the prior to the specified confidence level.

With the Black-Litterman Reference Model we could rewrite formula (54) using the posterior variance of the return instead of τΣ yielding:

<!-- formula-not-decoded -->

Otherwise their Consistency Measure and it's use is the same for both reference models.

## He and Litterman's Lambda

He and Litterman (1999) use a measure, Λ, to measure the impact of each view on the posterior.  They define the Black-Litterman unconstrained posterior portfolio as a blend of the equilibrium portfolio (prior) and a contribution from each view, that contribution is measured by Λ.

Deriving the formula for Λ we will start with formula (9) and substitute in the various values from the posterior distribution.

<!-- formula-not-decoded -->

We substitute the return from formula (25) for  

<!-- formula-not-decoded -->

We will first simplify the covariance term

<!-- formula-not-decoded -->

Then we can define

<!-- formula-not-decoded -->

And finally rewrite as

<!-- formula-not-decoded -->

Our goal is to simplify the formula to the form

<!-- formula-not-decoded -->

In order to find Λ we substitute formula (60) into (58) and then gather terms.

<!-- formula-not-decoded -->

So we can see that along with (59), the following formula defines Λ.

<!-- formula-not-decoded -->

He and Litterman's Λ represents the weight on each of the view portfolios on the final posterior weight. As a result, we can use Λ as a measure of the impact of our views.

## Braga and Natale and Tracking Error Volatility

Braga and Natale (2007) propose the use of tracking error between the posterior and prior portfolios as a measure of distance from the prior.  Tracking error is commonly used by investors to measure risk versus a benchmark, and can be used as an investment constraint.  As it is so commonly used, most investors have an intuitive understanding and ga level of comfort with TEV. Tracking error volatility is defined as

<!-- formula-not-decoded -->

Where w actv Active weights, or active portfolio

-  w Weight in the investor's portfolio
- w r Weight in the reference portfolio
-  Covariance matrix of returns

They also derive the formula for tracking error sensitivities as follows:  Given that

<!-- formula-not-decoded -->

and we can further refine

<!-- formula-not-decoded -->

Then we can use the chain rule to decompose the sensitivity of TEV to the views

<!-- formula-not-decoded -->

We can solve for the first term of formula (63) directly,

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Solving for the second term of formula (63) is slightly more complicated.

<!-- formula-not-decoded -->

This result is somewhat different from that found in the Braga and Natale (2007) paper because we use the form of the Black-Litterman model which requires less matrix inversions.  The formula for the sensitivities is

<!-- formula-not-decoded -->

Braga and Natale work through a fairly simple example in their paper.  I have been unable to reproduce either their equilibrium or their mixing results.  Given their posterior distribution as presented in the paper one can easily reproduce their TEV results.

One advantage of the TEV is that most investors are familiar with it, and so they will have some intuition as to what it represents.  The consistency metric introduced by Fusai and Meucci (2003) will not be as familiar to investors.

## Relative Entropy and the Kullback-Leibler Information Criteria

For a third measure of the impact of the views on the posterior distribution, we can  turn to Information Theory.  The most common approach in Information Theory for measuring the distance between two distributions is to use a relative entropy measure.  A widely used relative entropy is the KullbackLeibler Information Criteria (KLIC).  It measures the incremental amount of information required to represent the posterior given the prior.  As such it can be a useful tool for measuring the impact of the views in the Black-Litterman model.

The continuous form of the KLIC is shown below:

<!-- formula-not-decoded -->

We can apply it to the Black-Litterman Model where P and Q are the probability density functions (PDF) for the posterior and prior distributions respectively.

From formula (65) we can see why the KLIC is not a true distance measure.  It is not symmetric, the measure from p to q will in general not be equal to the measure from q to p.  One approach to making it symmetric is to formulate it

<!-- formula-not-decoded -->

It is often used in it's discrete form, shown below

<!-- formula-not-decoded -->

- p i Posterior weight for asset (i)
- q i Prior weight for asset (i)

In the discrete form we could use it to measure the distance from the prior weights to the posterior weights.  However, there are some drawbacks to using the discrete KLIC to measure the added information content of the posterior versus the prior.  One drawback is that in order to use the discrete KLIC we require  p i ≥ 0 and q i &gt; 0 ∀ i . If we are using constrained optimization and a no-short selling constraint then we can work around this restriction, but in the general case it is not a good metric.

If we use the continuous distributions of P and Q in formula (65), we will not suffer from the problems which affect the discrete KLIC. In order to proceed, we first need to define P and Q.  Given that both P and Q are the multivariate normal distribution, their probability density function is:

<!-- formula-not-decoded -->

Substituting formula (67) into (65) for both the prior and posterior distribution, and evaluating the integral we arrive at the formula for the KLIC between two multi-variate normal distributions.

<!-- formula-not-decoded -->

If we set Σ post = Σ pre then we can simplify formula (68) dramatically.  The first term goes to 0, the second and fourth terms cancel out as the tr  -1 -N = tr  I N -N = 0 .  That leaves only the third term which is the Mahalanobis Distance, same as formula (54).  Thus, we can see that the Consistency Metric of Fusai and Meucci (2003) is related to the continuous KLIC of the distributions.

The KLIC is a relative measure, this means that while we can test the impact of differing views on the posterior distribution for a given problem, we cannot easily compare the impact across problems using the KLIC.  Further, because the measure is not absolute like  TEV or the Mahalanobis Distance, it will be harder to develop intuition based on the scale of the KLIC.

## A Demonstration of the Measures

Now we will work a sample problem to illustrate all of the metrics, and to provide some comparison of their features. We will start with the equilibrium from He and Litterman (1999) and for Example 1 use the views from their paper, Germany will outperform other European markets by 5% and Canada will outperform the US by 4%.

Table 8 - Example 1 Returns and Weights, equilibrium from He and Litterman, (1999).

| Asset     |    P 0 |    P 1 | μ    | μ eq   | w eq /(1+τ)   | w*    | w* - w eq /(1+τ)   |
|-----------|--------|--------|------|--------|---------------|-------|--------------------|
| Australia |  0     |  0     | 4.45 | 3.9    | 16.4          | 1.5%  | -14.9%             |
| Canada    |  0     |  1     | 9.06 | 6.9    | 2.1%          | 53.3% | 51.2%              |
| France    | -0.295 |  0     | 9.53 | 8.4    | 5.0%          | -3.3% | -8.3%              |
| Germany   |  1     |  0     | 11.3 | 9      | 5.2%          | 33.1% | 27.9%              |
| Japan     |  0     |  0     | 4.65 | 4.3    | 11.0%         | 11.0% | 0.0%               |
| UK        | -0.705 |  0     | 6.98 | 6.8    | 11.8%         | -7.8% | -19.6%             |
| USA       |  0     | -1     | 7.31 | 7.6    | 58.6%         | 7.3%  | -51.3%             |
| q         |  5     |  4     |      |        |               |       |                    |
| ω/τ       |  0.02  |  0.017 |      |        |               |       |                    |

Table 9 - Impact Measures for Example 1

| Measure                    | Value (Confidence Level)   | Sensitivity (V1)   | Sensitivity (V2)   |
|----------------------------|----------------------------|--------------------|--------------------|
| Theil's Measure            | 1.67 (0.041)               | 1.15               | 2.21               |
| Fusai and Meucci's Measure | 0.87 (0.00337)             | -0.18              | -0.33              |
| Λ                          |                            | 0.292              | 0.538              |
| TEV                        | 8.20%                      | 0.697              | 1.309              |
| KLIC                       | 1.222                      |                    |                    |

Table (8) illustrates the results of applying the views and Table (9) displays the various impact measures.  If we examine the change in the estimated returns vs the equilibrium, we see where the USA returns decreased by 29 bps, but the allocation decreased 51.3% caused by the optimizer favoring Canada whose returns increased by 216 bps and whose allocation increased by 51.2%.  This shows that what appear to be moderate changes in return forecasts can cause very large swings in the weights of the assets, a common issue with mean variance optimization.

Next looking at the impact measures, Theil's measure indicates that we can be confident at the 5% level that the views are consistent with the prior.  Fusai and Meucci's Mahalanobis Distance is less than 1, so in return space the new forecast return vector is less than one standard deviation from the prior estimates.  The consistency measure is 0.30%, which means we can be very confident that the posterior agrees with the prior.  The measure of Fusai and Meucci is much more confident that the posterior is consistent with the prior than Theil's measure is.

He and Litterman's Lambda indicates that the second view has a relative weight &gt; ½ which means it is impacting the posterior more significantly than the first view.

The TEV of the posterior portfolio is 8.20% which is significant in terms of how closely the posterior portfolio will track the equilibrium portfolio.  Given the examples from their paper this scenario seems

to have a very large TEV.

Next we change our confidence in the views by dividing the variance by 4, this will increase the change from the prior to the posterior and allow us to make some judgements based on the impact measures.

Table 10 - Example 2 Returns and Weights, equilibrium from He and Litterman, (1999).

| Asset     |    P 0 |   P 1 | μ    | w eq /(1+τ)   | w*     | w* - w eq /(1+τ)   |
|-----------|--------|-------|------|---------------|--------|--------------------|
| Australia |  0     |     0 | 4.72 | 16.4          | 1.5%   | -14.9%             |
| Canada    |  0     |     1 | 10.3 | 2.1%          | 83.9%  | 81.8%              |
| France    | -0.295 |     0 | 10.2 | 5.0%          | -7.7%  | -12.7%             |
| Germany   |  1     |     0 | 12.4 | 5.2%          | 48.1%  | 32.9%              |
| Japan     |  0     |     0 | 4.84 | 11.0%         | 11.0%  | 0.0%               |
| UK        | -0.705 |     0 | 7.09 | 11.8%         | -18.4% | -30.2%             |
| USA       |  0     |    -1 | 7.14 | 58.6%         | -23.2% | -81.8%             |
| q         |  5     |     4 |      |               |        |                    |
| ω/τ       |  0.01  |     0 |      |               |        |                    |

Table 11 - Impact Measures for Example 2

| Measure                    | Value (Confidence Level)   | Sensitivity (V1)   | Sensitivity (V2)   |
|----------------------------|----------------------------|--------------------|--------------------|
| Theil's Measure            | 2.607 (0.079)              | 3.32               | 6.66               |
| Fusai and Meucci's Measure | 2.121 (0.0470)             | -2.1               | -4.06              |
| Λ                          |                            | 0.450              | 0.859              |
| TEV                        | 12.90%                     | 1.057              | 2.069              |
| KLIC                       | 8.090                      |                    |                    |

Examining the updated results in Table (10) we see that the changes to the forecast returns have increased and the changes to the asset allocation have become even more extreme.  We now have an 80% increase in the allocation to Canada and an 80% decrease in the allocation to the USA.  From Table (11) we can see that Theil's measure has increased and we are no longer confident at the 5% level that the views are consistent with the prior estimates.  Fusai and Meucci's measure now is close to the 5% confidence level that the posterior is consistent with the prior.  It is unclear in practice what bound we would want to use, but 5% is a very common confidence level to use for statistical tests.

Once again we see the He and Litterman's Lambda shows the second view having more of an impact on the final weights.  In this scenario it is now up to 86%.

The TEV has increased, and is now 12.90% which seems very high and likely outside the tolerance.

The KLIC has increased 8x indicating that the posterior is significantly different from the prior.

Next we change our confidence in the views by multiplying the variance by 4, this will decrease the change from the prior to the posterior and allow us to make some judgements based on the impact measures.

Table 12 - Example 3 Returns and Weights, equilibrium from He and Litterman, (1999).

| Asset     |    P 0 |   P 1 | μ    | w eq /(1+τ)   | w*    | w* - w eq /(1+τ)   |
|-----------|--------|-------|------|---------------|-------|--------------------|
| Australia |  0     |  0    | 4.15 | 16.4          | 1.5%  | -14.9%             |
| Canada    |  0     |  1    | 7.8  | 2.1%          | 22,7% | 20.6%              |
| France    | -0.295 |  0    | 8.85 | 5.00%         | 1.6%  | -3.5%              |
| Germany   |  1     |  0    | 9.96 | 5.2%          | 16.8% | 11.6%              |
| Japan     |  0     |  0    | 4.45 | 11.0%         | 11.0% | 0.0%               |
| UK        | -0.705 |  0    | 6.86 | 11.8%         | 3.7%  | -8.1%              |
| USA       |  0     | -1    | 7.47 | 58.6%         | 38.0% | -20.6%             |
| q         |  5     |  4    |      |               |       |                    |
| ω/τ       |  0.09  |  0.07 |      |               |       |                    |

Table 13 - Impact Measures for Example 2

| Measure                    | Value (Confidence Level)   | Sensitivity (V1)   | Sensitivity (V2)   |
|----------------------------|----------------------------|--------------------|--------------------|
| Theil's Measure            | 0.687 (0.0073)             | 0.086              | 0.159              |
| Fusai and Meucci's Measure | 0.147 (0.0000)             | -0.000547          | -0.000933          |
| Λ                          |                            | 0.120              | 0.220              |
| TEV                        | 3.40%                      | 0.272              | 0.531              |
| KLIC                       | 0.121                      |                    |                    |

In this scenario we see that Theil's measure now shows us confident at the 1% level that the views are consistent with the prior estimates.  Fusai and Meucci's Consistency Measure is very low, confident to more than 99.999% indicating this is a highly plausible scenario.  Lambda for the second view is now less than 25% and about ½ that for the first view.  This indicates that neither view is having a large impact on the posterior.  The TEV is down to a manageable 3.4% and all the discrete KLIC measures have decreased as the impact of the views has lessened.  The continuous KLIC measure seems to move the most dramatically of the KLIC measures.  The continuous KLIC is now actually less than Fusai and Meucci's Mahalanobis Distance which indicates that the changes in the posterior Covariance matrix are reducing the Mahalanobis Distance calculation embedded in that metric.

Theil's test ranged from a high of 99.27% confident to a low of 92.1% confident that the views were consistent with the prior estimates.  This indicates that using a threshold of 95-98% for a confidence level would likely give good results, e.g. we can force the test to fail.

Fusai and Meucci's Consistency measure ranged from 99.99% confident to 95.3% confident,

indicating the posterior was generally highly consistent with the prior by their measure.  Fusai and Meucci present that an investor may have a requirement that the confidence level be 5%.  In light of these results that would seem to be a fairly large value.  The sensitivities of the Consistency measure scale with the measure, and for low values of the measure the sensitivities are very low.

He and Litterman's Lambda ranged from a low of 22% for the second view to a high of 86%.  This is consistent with the impact of the second view on the weights, where in the first two scenarios the weights of the United States and Canada were significantly impacted by the view.

Across the three scenarios the TEV increased from 3.4% in the low confidence case to 12.9% in the high confidence case.  The latter value for the TEV is very large.  It is not clear what a realistic threshold for the TEV is in this case, but these values are likely towards the upper limit that would be tolerated.  The sensitivities of the TEV scale with the TEV, so for posteriors with low TEV the sensitivities are lower as well.

The KLIC ranged over one order of magnitude for the 16x change in the confidence in the views.

In analyzing these various measures of the tilt caused by the views, the TEV and discrete KLIC of the weights measure the impact of the views and the optimization process, which we can consider as the final outputs.  If the investor is concerned about limits on TEV, they could be easily added as constraints on the optimization process.

He and Litterman's Lambda measures the weight of the view on the posterior weights, but only in the case of an unconstrained optimization.  This makes it suitable for measuring impact and being a part of the process, but it cannot be used as a constraint in the optimization process.

Theil's Compatibility measure, Fusai and Meucci's Consistency measure, the KLIC measure the posterior distribution, including the returns and the covariance matrix. The latter more directly measures the impact of the views on the posterior because it includes the impact of the views on the covariance matrix.

## Two-Factor Black-Litterman

Krishnan and Mains (2005) developed an extension to the alternate reference model which allows the incorporation of additional uncorrelated market factors.  The main point they make is that the BlackLitterman model measures risk, like all MVO approaches, as the covariance of the assets. They advocate for a richer measure of risk. They specifically focus on a recession indicator, given the thesis that many investors want assets which perform well during recessions and thus there is a positive risk premium associated with holding assets which do poorly during recessions.  Their approach is general and can be applied to one or more additional market factors given that the market has zero beta to the factor and the factor has a non-zero risk premium.

They start from the standard quadratic utility function (6), but add an additional term for the new market factor(s).

<!-- formula-not-decoded -->

U is the investors utility, this is the objective function during portfolio optimization.

w is the vector of weights invested in each asset

Π is the vector of equilibrium excess returns for each asset

Σ is the covariance matrix for the assets

δ 0 is the risk aversion parameter of the market δ j is the risk aversion parameter for the j-th additional risk factor β j is the vector of exposures to the j-th additional risk factor

Given their utility function as shown in formula (69) we can take the first derivative with respect to w in order to solve for the equilibrium asset returns.

<!-- formula-not-decoded -->

Comparing this to formula (7), the simple reverse optimization formula, we see that the equilibrium excess return vector (Π) is a linear composition of (7) and a term linear in the β j values.  This matches our intuition as we expect assets exposed to this extra factor to have additional return above the equilibrium return.

We will further define the following quantities:

r m as the return of the market portfolio.

f j as the time series of returns for the factor r j as the return of the replicating portfolio for risk factor j.

In order to compute the values of δ we will need to perform a little more algebra.  Given that the market has no exposure to the factor, then we can find a weight vector, v j , such that v j T  β j = 0. In order to find v j we perform a least squares fit of ∣ ∣ f j -v j T ∣ ∣ subject to the above constraint.  v 0 will be the market portfolio, and v 0 β j = 0 ∀ j by construction.  We can solve for the various values of δ by multiplying formula (70) by v and solving for δ 0 .

<!-- formula-not-decoded -->

By construction  v 0 β j = 0, and v 0 Π = r m , so

<!-- formula-not-decoded -->

For any j ≥ 1 we can multiply formula (70) by v j and substitute  δ 0 to get

<!-- formula-not-decoded -->

Because these factors must all be independent and uncorrelated, then v i β j = 0 ∀ i ≠ j so we can solve for each δ j .

<!-- formula-not-decoded -->

The authors raise the point that this is only an approximation because the quantity ∣ ∣ f j -v j T ∣ ∣ may not be identical to 0. The assertion that  v i β j = 0 ∀ i ≠ j may also not be satisfied for all i and j.  For the case of a single additional factor, we can ignore the latter issue.

In order to transform these formulas so we can directly use the Black-Litterman model, Krishnan and Mains change variables, letting

<!-- formula-not-decoded -->

Substituting back into (69) we are back to the standard utility function

<!-- formula-not-decoded -->

and from formula (11)

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We can directly substitute   and  Q into formula (30) for the posterior returns in the BlackLitterman model in order to compute returns given the additional factors.  Note that these additional factor(s) do not impact the posterior variance in any way.

Krishnan and Mains work an example of their model for world equity models with an additional recession factor.  This factor is comprised of the Altman Distressed Debt index and a short position in the S&amp;P 500 index to ensure the market has a zero beta to the factor.  They work through the problem for the case of 100% certainty in the views.  They provide all of the data needed to reproduce their results given the set of formulas in this section.  In order to perform all the regressions, one would need to have access to the Altman Distressed Debt index along with the other indices used in their paper.

## Future Directions

Future directions for this research include reproducing the results from the original papers, either Black and Litterman (1991) or Black and Litterman (1992).  These results have the additional complication of including currency returns and partial hedging.

Later versions of this document should include more information on process and a synthesized model containing the best elements from the various authors.  A full example from the CAPM equilibrium, through the views to the final optimized weights would be useful, and a worked example of the two factor model from Krishnan and Mains (2005) would also be useful.

Meucci (2006) and Meucci (2008) provide further extensions to the Black-Litterman Model for nonnormal views and views on parameters other than return.  This allows one to apply the Black-Litterman Model to new areas such as alternative investments or derivatives pricing.  His methods are based on simulation and do not provide a closed form solution.  Further analysis of his extensions will be provided in a future revision of this document.

## Literature Survey

This section will provide a quick overview of the references to Black-Litterman in the literature.

The initial paper, Black and Litterman (1991) provides some discussion of the model, but does not include significant details and also does not include all the data necessary to reproduce their results. They introduce a parameter, weight on views, which is used in a few of the other papers but not clearly defined.  It appears to be the fraction [P T Ω -1 P]((τΣ) -1  + P T Ω -1 P) -1 .  This represents the weight of the view returns in the mixing.  As Ω → 0, then the weight on views → 100%.

Their second paper on the model, Black and Litterman (1992), provides a good discussion of the model along with the main assumptions.  The authors present several results and most of the input data required to generate the results, however they do not document all their assumptions in any easy to use fashion.   As a result, it is not trivial to reproduce their results.  They provide some of the key equations required to implement the Black-Litterman model, but they do not provide any equations for the posterior variance.

He and Litterman (1999) provide a clear and reproducible discussion of Black-Litterman. There are still a few fuzzy details in their paper, but along with Idzorek (2005) one can recreate the mechanics of the Black-Litterman model.  Using the He and Litterman source data, and their assumptions as documented in their paper one can reproduce their results.

Idzorek (2005) provides his inputs and assumptions allowing his results to be reproduced.  During this process of reproducing their results, I identified the fact that Idzorek does not handle the posterior variance the same way as He and Litterman.

Bevan and Winkelmann (1998) and the chapter from Litterman's book Litterman, et al, (2003) do not shed any further light on the details of the algorithm.  Neither provides the details required to build the model or  to reproduce any results they might discuss.  Bevan and Winkelmann (1998) provide details on how they use Black-Litterman as part of their broader Asset Allocation process at Goldman Sachs, including some calibrations of the model which they perform.  This is useful information for anybody planning on building Black-Litterman into an ongoing asset allocation process.

Satchell and Scowcroft (2000) claim to demystify Black-Litterman, but they don't provide enough details to reproduce their results, and they seem to have a very different view on the parameter τ than the other authors do.  I see no intuitive reason to back up their assertion that τ should be set to 1. They provide a detailed derivation of the Black-Litterman 'master formula'..

Christadoulakis (2002), and Da and Jagnannathan (2005) are teaching notes for Asset Allocation classes.  Christadoulakis (2002) provides some details on the Bayesian mechanisms, the assumptions of the model and enumerates the key formulas for posterior returns.  Da and Jagnannathan (2005) provides some discussion of an excel spreadsheet they build and work through a simple example in the content of their spreadsheet.

Herold (2003) provides an alternative view of the problem where he examines optimizing alpha generation, essentially specifying that the sample distribution has zero mean..  He provides some additional measures which can be used to validate that the views are reasonable.

Koch (2005) is a powerpoint presentation on the Black-Litterman model. It includes derivations of the 'master formula' and the alternative form under 100% certainty.  He does not mention posterior variance, or show the alternative form of the 'master formula' under uncertainty (general case).

Krishnan and Mains (2005) provide an extension to the Black-Litterman model for an additional factor which is uncorrelated with the market.  They call this the Two-Factor Black-Litterman model and they show an example of extending Black-Litterman with a recession factor.  They show how it intuitively impacts the expected returns computed from the model.

Mankert (2006) provides a nice solid walk through of the model and provides a detailed transformation between the two specifications of the Black-Litterman 'master formula' for the estimated asset returns. She also provides some new intuition about the value τ, from the point of view of sampling theory.

Meucci (2006) provides a method to use non-normal views in Black-Litterman. Meucci (2008) extends this method to any model parameter, and allow for both analysis of the full distribution as well as scenario analysis.

Braga and Natale (2007) describes a method of calibrating the uncertainty in the views using Tracking Error Volatility (TEV).  This metric is a well known for it's use in benchmark relative portfolio management.

Several of the other authors refer to a reference Firoozy and Blamont, Asset Allocation Model, Global Markets Research, Deutsche Bank, July 2003.  I have been unable to find a copy of this document.  I will at times still refer to this document based on comments by other authors.  After reading other authors references to their paper, I believe my approach to the problem is somewhat similar to theirs.

## References

Many of these references are available on the Internet.  I have placed a Black-Litterman resources page on my website, (www.blacklitterman.org) with links to many of these papers.

Beach and Orlov (2006). An Application of the Black-Litterman Model with EGARCH-M-Derived views for International Portfolio Management. Steven Beach and Alexei Orlov, September 2006.

Bevan and Winkelmann (1998) Using the Black-Litterman Global Asset Allocation Model: Three Years of Practical Experience, Bevan and Winkelmann, June 1998.  Goldman Sachs Fixed Income Research paper.

Black and Litterman (1991) Global Portfolio Optimization, Fischer Black and Robert Litterman, 1991. Journal of Fixed Income, 1991.

Black and Litterman (1992) Global Portfolio Optimization, Fischer Black and Robert Litterman, 1992. Financial Analysts Journal, Sept/Oct 1992.

Braga and Natale (2007) TEV Sensitivity to Views in Black-Litterman Model, Maria Debora Braga and Francesco Paolo Natale, 2007.

Christadoulakis (2002) Bayesian Optimal Portfolio Selection: The Black-Litterman Approach, Christadoulakis, 2002. Class Notes.

Da and Jagnannathan (2005) Teaching Note on Black-Litterman Model, Da and Jagnannathan, 2005. Teaching notes.

DeGroot (1970) Optimal Statistical Decisions, 1970. Wiley Interscience.

Frost and Savarino (1986) An Empirical Bayes Approach to Efficient Portfolio Selection, Peter Frost and James Savarino, Journal of Financial and Quantitative Analysuis, Vol 21, No 3, September 1986.

Fusai and Meucci (2003) Assessing Views, Risk Magazine, 16 , 3, S18-S21.

He and Litterman (1999) The Intuition Behind Black-Litterman Model Portfolios,  He and Robert Litterman, 1999. Goldman Sachs Asset Management Working paper.

Herold (2003), Portfolio Construction with Qualitative Forecasts, Ulf Herold, 2003. J. of Portfolio Management, Fall 2003, p61-72.

Herold (2005), Computing Implied Returns in a Meaningful Way, Ulf Herold, 2005, Journal of Asset Management, Vol 6, 1, 53-64.

Idzorek (2005), A Step-By-Step guide to the Black-Litterman Model, Incorporating User-Specified Confidence Levels, Thomas Idzorek, 2005.  Working paper.

Idzorek (2006), Strategic Asset Allocation and Commodities, Thomas Idzorek, 2006. Ibbotson White Paper.

Koch (2005) Consistent Asset Return Estimates. The Black-Litterman Approach. Cominvest presentation.

Krishnan and Mains (2005), The Two-Factor Black-Litterman Model, Hari Krishnan and Norman Mains, 2005.  July 2005, Risk Magazine.

Litterman, et al (2003) Beyond Equilibrium, the Black-Litterman Approach, Litterman, 2003.  Modern

Investment Management: An Equilibrium Approach by Bob Litterman and the Quantitative Research Group, Goldman Sachs Asset Management, Chapter 7.

Mankert (2006) The Black-Litterman Model - Mathematical and Behavioral Finance Approaches Towards its Use in Practice, Mankert, 2006.  Licentiate Thesis.

Meucci (2005), Risk and Asset Allocation, 2005. Springer Finance.

Meucci (2006), Beyond Black-Litterman in Practice: A Five-Step Recipe to Input Views on nonNormal Markets, Attilio Meucci, Working paper.

Meucci (2008), Fully Flexible Views: Theory and Practice, Attilio Meucci, Working paper.

Qian and Gorman (2001), Conditional Distribution in Portfolio Theory, Edward Qian and Stephen Gorman, Financial Analysts Journal, September, 2001.

Salomons (2007), The Black Litterman Model, Hype or Improvement? Thesis.

Satchell and Scowcroft (2000) A Demystification of the Black-Litterman Model: Managing Quantitative and Traditional Portfolio Construction, Satchell and Scowcroft, 2000, J. of Asset Management, Vol 1, 2, 138-150..

Theil (1971), Principles of Econometrics, Henri Theil, Wiley.

## Appendix A

This appendix includes the derivation of the Black-Litterman master formula using Theil's Mixed Estimation approach which is based on Generalized Least Squares.

## Theil's Mixed Estimation Approach

This approach is from Theil (1971) and is similar to the reference in the original Black and Litterman, (1992) paper. Koch (2005) also includes a derivation similar to this.

If we start with a prior distribution for the returns.  Assume a linear model such as

<!-- formula-not-decoded -->

Where π is the mean of the prior return distribution, β is the expected return and u is the normally distributed residual with mean 0 and variance Φ.

Next we consider some additional information, the conditional distribution.

<!-- formula-not-decoded -->

Where q is the mean of the conditional distribution and v is the normally distributed residual with mean 0 and variance Ώ.

Both Ώ and Σ are assumed to be non-singular.

We can combine the prior and conditional information by writing:

<!-- formula-not-decoded -->

Where the expected value of the residual is 0, and the expected value of the variance is

<!-- formula-not-decoded -->

We can then apply the generalized least squares procedure, which leads to estimating β as

<!-- formula-not-decoded -->

This can be rewritten without the matrix notation as

<!-- formula-not-decoded -->

We can derive the expression for the variance using similar logic.  Given that the variance is the expectation of   - 2 , then we can start by substituting formula A.3 into A.5

<!-- formula-not-decoded -->

This simplifies to

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The variance is the expectation of formula A.7 squared.

<!-- formula-not-decoded -->

We know from our assumptions above that E  uu' = , E  vv ' = and E  uv ' = 0 because u and v are independent variables, so taking the expectations we see the cross terms are 0

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

And we know that for the Black-Litterman model, x is the identity matrix and = so after we make those substitutions we have

<!-- formula-not-decoded -->

## Appendix B

This appendix contains a derivation of the Black-Litterman master formula using the standard Bayesian approach for modeling the posterior of two normal distributions.  One additional derivation is in [Mankert, 2006] where she derives the Black-Litterman 'master formula' from Sampling theory, and also shows the detailed transformation between the two forms of this formula.

## The PDF Based Approach

The PDF Based Approach follows a Bayesian approach to computing the PDF of the posterior distribution, when the prior and conditional distributions are both normal distributions.  This section is based on the proof shown in [DeGroot, 1970].  This is similar to the approach taken in [Satchell and Scowcroft, 2000].

The method of this proof is to examine all the terms in the PDF of each distribution which depend on E(r), neglecting the other terms as they have no dependence on E(r) and thus are constant with respect to E(r).

Starting with our prior distribution, we derive an expression proportional to the value of the PDF.

P(A) ∝ N(x,S/n) with n samples from the population.

So ξ(x) the PDF of P(A) satisfies

<!-- formula-not-decoded -->

Next, we consider the PDF for the conditional distribution.

P(B|A) ∝ N(μ,Σ)

So ξ(μ|x) the PDF of P(B|A) satisfies

<!-- formula-not-decoded -->

Substituting B.1 and B.2 into formula (1) from the text, we have an expression which the PDF of the posterior distribution will satisfy.

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Considering only the quantity in the exponent and simplifying

<!-- formula-not-decoded -->

If we introduce a new term y, where

<!-- formula-not-decoded -->

and then substitute in the second term

<!-- formula-not-decoded -->

Then add

0

=

y

2

 -

1



S

/

n

 -

1

- -

1



x



S

/

n

 -

1



2

 -

1



S

/

n

 -

1

 -

1

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The second term has no dependency on E(r), thus it can be included in the proportionalality factor and we are left we

<!-- formula-not-decoded -->

Thus the posterior mean is y as defined in formula A.12, and the variance is

<!-- formula-not-decoded -->

## Appendix C

This appendix provides a derivation of the alternate format of the posterior variance.  This format does not require the inversion of Ω, and thus is more stable computationally.

<!-- formula-not-decoded -->

```
((τΣ) -1  + P T Ω -1 P) -1 P T (P T ) -1 = ((P T ) -1 (τΣ) -1  + (P T ) -1 P T Ω -1 P) -1 (P T ) -1 = ((τΣP T  ) -1 + Ω -1 P) -1 (P T ) -1 = ((τΣP T  ) -1 + Ω -1 P) -1 (P T ) -1 = (((τΣP T  ) -1 + Ω -1 P) -1 (τΣ)(τΣ) -1 (P T ) -1 = ((τΣP T  ) -1  + Ω -1 P) -1 (τΣ)(P T τΣ) -1 = ((τΣP T  ) -1  + Ω -1 P) -1 (τΣ)(P T τΣ) -1 = (τΣ)(P T τΣ) -1 = ((τΣP T  ) -1  + Ω -1 P)((τΣ) -1  + P T Ω -1 P) -1 (τΣ)(P T τΣ) -1  - (τΣP T  ) -1 ((τΣ) -1  + P T Ω -1 P) -1 =     (Ω -1 P)((τΣ) -1  + P T Ω -1 P) -1 (τΣ)(P T τΣ) -1  - (τΣP T  ) -1 ((τΣ) -1  + P T Ω -1 P) -1 =     (Ω -1 P)((τΣ) -1  + P T Ω -1 P) -1 = (Ω -1 P)[(P -1 Ω)(P -1 Ω) -1 ((τΣ) -1  + P T Ω -1 P) -1 ] =    (Ω -1 P)[(P -1 Ω)((τΣ) -1  P -1 Ω  + P T Ω -1 PP -1 Ω ) -1 ] =    (Ω -1 P)[(P -1 Ω)((τΣ) -1  P -1 Ω  + P T ) -1 ] =    (Ω -1 P)[(P -1 Ω)((τΣ) -1  P -1 Ω  + P T ) -1 (PτΣ) -1 (PτΣ)] =    (Ω -1 P)[(P -1 Ω)((PτΣ) - (τΣ) -1  P -1 Ω  + (PτΣ) - P T ) -11 (PτΣ)] =    (Ω -1 P)[(P -1 Ω)(Ω  + PτΣP T ) -11 (PτΣ)] =    (Ω -1 P)[(Ω -1 P) -1 (P(τΣ)P T  + Ω) -1  (PτΣ)] =    (P(τΣ)P T  + Ω) -1  P(τΣ) (τΣ)(P T τΣ) -1  - (P(τΣ)P T  + Ω) -1  P(τΣ) = (τΣP T  ) -1 ((τΣ) -1  + P T Ω -1 P) -1 (τΣP T  )(τΣ)(P T τΣ) -1  - (τΣP T  )(P(τΣ)P T  + Ω) -1  P(τΣ) = ((τΣ) -1  + P T Ω -1 P) -1 (τΣ)(P T τΣ)(P T τΣ) -1  - (τΣP T  )(P(τΣ)P T  + Ω) -1  P(τΣ) = ((τΣ) -1  + P T Ω -1 P) -1 (τΣ)   - (τΣP T  )(P(τΣ)P T  + Ω) -1  (PτΣ) = ((τΣ) -1  + P T Ω -1 P) -1
```

## Appendix D

This appendix presents a derivation of the alternate formulation of the Black-Litterman master formula for the posterior expected return.  Starting from formula (29) we will derive formula (30).

<!-- formula-not-decoded -->

## Appendix E

This section of the document summarizes the steps required to implement the Black-Litterman model.

You can use this road map to implement either the He and Litterman version of the model, or the Idzorek version of the model.  The Idzorek version of the Black-Litterman model leaves out two steps.

Given the following inputs

- w Equilibrium weights for each asset class.  Derived from capitalization weighted CAPM Market portfolio,
- Σ Matrix of covariances between the asset classes. Can be computed from historical data.
- r f Risk free rate for base currency
- δ The risk aversion coefficient of the market portfolio.  This can be assumed, or can be computed if one knows the return and standard deviation of the market portfolio.
- τ A measure of uncertainty of the equilibrium variance.  Usually set to a small number of the order of 0.025 - 0.050.

First we use reverse optimization to compute the vector of equilibrium returns, Π using formula (7).

- (7) = w

Then we formulate the investors views, and specify P, Ω ,  and Q.  Given k views and n assets, then P is a k × n matrix where each row sums to 0 (relative view) or 1 (absolute view). Q is a k × 1 vector of the excess returns for each view. Ω is a diagonal k × k matrix of the variance of the views, or the confidence in the views.  As a starting point, most authors call for the values of ω i to be set equal to p T τΣ i p (where p is the row from P for the specific view).

Next assuming we are uncertain in all the views, we apply the Black-Litterman 'master formula' to compute the posterior estimate of the returns using formula (30).

<!-- formula-not-decoded -->

This following two steps are not needed when using the alternative reference model.  In the alternative reference model  p = .

We compute the posterior variance using formula (35).

<!-- formula-not-decoded -->

Closely followed by the computation of the sample variance from formula (32).

- (32)  p = M

And now we can compute the portfolio weights for the optimal portfolio on the unconstrained efficient frontier from formula (9).

<!-- formula-not-decoded -->