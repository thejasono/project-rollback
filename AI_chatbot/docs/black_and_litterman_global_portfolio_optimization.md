<!-- image -->

Global Portfolio Optimization

Author(s): Fischer Black and Robert Litterman

Source: Financial Analysts Journal , Sep. - Oct., 1992, Vol. 48, No. 5 (Sep. - Oct., 1992),

pp. 28-43

Published by: Taylor &amp; Francis, Ltd.

Stable URL: https://www.jstor.org/stable/4479577

JSTOR is a not-for-profit service that helps scholars, researchers, and students discover, use, and build upon a wide range of content in a trusted digital archive. We use information technology and tools to increase productivity and facilitate new forms of scholarship. For more information about JSTOR, please contact support@jstor.org.

Your use of the JSTOR archive indicates your acceptance of the Terms &amp; Conditions of Use, available at https://about.jstor.org/terms

<!-- image -->

Taylor &amp; Francis, Ltd.  is collaborating with JSTOR to digitize, preserve and extend access to Financial Analysts Journal

## Global Portfolio Optimization

## Fischer Black and Robert Litterman

Quantitative asset allocation models have not played the important role they should in global portfolio management. A good part of the problem is that such models are difficult to use and tend to result in portfolios that are badly behaved.

particular view influences portfolio weights, in accordance with the degree of confidence with which he holds the view.

Investors with global portfolios of equities and bonds are generally aware that their asset allocation decisions-the proportions of funds they invest in the asset classes of different countries and the degrees of currency hedging-are the most important investment decisions they make. In deciding on the appropriate allocation, they are usually comfortable making the simplifying assumption that their objective is to maximize expected return for a given level of risk (subject, in most cases, to various types of constraints).

These unreasonable results stem from two well recognized problems. First, expected returns are very difficult to estimate. Investors typically have knowledgeable views about absolute or relative returns in only a few markets. A standard optimization model, however, requires them to provide expected returns for all assets and currencies. Thus investors must augment their views with a set of auxiliary assumptions, and the historical returns they often use for this purpose provide poor guides to future returns.

Consideration of the global CAPM equilibrium can significantly improve the usefulness of these models. In particular, equilibrium returns for equities, bonds and currencies provide neutral starting points for estimating the set of expected excess returns needed to drive the portfolio optimization process. This set of neutral weights can then be tilted in accordance with the investor's views.

If the investor has no particular views about asset returns, he can use the neutral values given by the equilibrium model. If the investor does have one or more views about the relative performances of assets, or their absolute performances, he can adjust equilibrium values in accordance with those views. Furthernore, the investor can control how strongly a 28

Second, the optimal portfolio asset weights and currency positions of standard asset allocation models are extremely sensitive to the return assumptions used. The two problems compound each other; the standard model has no way to distinguish strongly held views from auxiliary assumptions, and the optimal portfolio it generates, given its sensitivity to the expected returns, often appears to bear little or no relation to the views the investor wishes to express. In practice, therefore, despite the obvious conceptual attractions of a quantitative approach, few global investment managers regularly allow quantitative models to play a major role in their asset allocation decisions.

This article describes an approach that provides an intuitive solution to the two problems that have plagued quantitative asset allocation models. The key is combining two established tenets of modern portfolio theory-the mean-variance optimization framework of Markowitz and the capital asset pricing model (CAPM) of Sharpe and Lintner.2

Copyright 1991 by Goldman Sachs.

Given the straightforward mathematics of this optimization problem, the many correlations among global asset classes required in measuring risk, and the large amounts of money involved, one might expect that, in today's computerized world, quantitative models would play a dominant role in the global allocation process. Unfortunately, when investors have tried to use quantitative models to help optimize the critical allocation decision, the unreasonable nature of the results has often thwarted their efforts.' When investors impose no constraints, the models almost always ordain large short positions in many assets. When constraints rule out short positions, the models often prescribe "corner" solutions with zero weights in many assets, as well as unreasonably large weights in the assets of markets with small capitalizations.

## Glossary

## *"Asset Excess Returns:

In this article, returns on assets less the domestic short rate (see formulas in footnote 5).

## loBalance:

A measure of how close a portfolio is to the equilibrium portfolio.

## *Bencbmark Portfolio:

The standard used to define the risk of other portfolios. If a benchmark is defined, the risk of a portfolio is measured as the volatility of the tracking error-the difference between the portfolio's rerturns and those of the benchmark.

## * Currency Excess Returns:

Returns on forward contracts (see formulas in footnote 5).

## l-Expected Excess Returns:

Expected values of the distribution of future excess returns.

## *Equilibrium:

The condition in which means (see below) equilibrate the demand for assets with the outstanding supply.

## loEquilibrium Portfolio:

The portfolio held in equilibrium; in this article, market capitalization weights, 80% currency hedged.

## *Means:

Expected excess returns.

## *Neutral Portfolio:

An optimal portfolio given neutral views.

## NoNeutral Views:

Means when the investor has no views.

## *Normal Portfolio:

The portfolio that an investor feels comfortable with when he has no views. He can use the normal portfolio to infer a benchmark when no explicit benchmark exists.

## *'Risk Premiums:

Means implied by the equilibrium model.

Our approach allows the investor to combine his views about the outlook for global equities, bonds and currencies with the risk premiums generated by Black's global version of CAPM equilibrium.3 These equilibrium risk premiums are the excess returns that equate the supply and demand for global assets and currencies.

As we have noted, and will illustrate, the mean-variance optimization used in standard asset allocation models is extremely sensitive to the expected return assumptions the investor must provide. In our model, equilibrium risk premiums provide a neutral reference point for expected returns. This, in turn, allows the model to generate optimal portfolios that are much better behaved than the unreasonable portfolios that standard models typically produce, which often include large long and short positions unless otherwise constrained. Instead, our model gravitates toward a balanced-i.e., market-capitalization-weightedportfolio that tilts in the direction of assets favored by the investor.

drive optimization analysis. Equilibrium risk premiums provide a center of gravity for expected returns. The expected returns used in our optimization will deviate from equilibrium risk premiums in accordance with the investor's explicitly stated views. The extent of the deviations from equilibrium will depend on the degree of confidence the investor has in each view. Our model makes adjustments in a manner as consistent as possible with historical covariances of returns of different assets and currencies.

Our use of equilibrium allows investors to specify views in a much more flexible and powerful way than is otherwise possible. For example, rather than requiring the investor to have a view about the absolute return on every asset and currency, our approach allows the investor to specify as many or as few views as he wishes. In addition, the investor can specify views about relative returns and can specify a degree of confidence about each view.

Our model does not assume that the world is always at CAPM equilibrium, but rather that when expected returns move away from their equilibrium values, imbalances in markets will tend to push them back. We thus think it is reasonable to assume that expected returns are not likely to deviate too far from equilibrium values. This suggests that the investor may profit by combining his views about returns in different markets with the information contained in equilibrium prices and returns.

A set of examples illustrates how the incorporation of equilibrium into the standard asset allocation model makes it better behaved and enables it to generate insights for the global investment manager. To that end, we start with a discussion of how equilibrium can help an investor translate his views into a set of expected returns for all assets and currencies. We then follow with a set of applications of the model that illustrate how the equilibrium solves the problems that have traditionally led to unreasonable results in standard mean-variance models.

## Neutral Views

Why should an investor use a global equilibrium model to help make his global asset allocation decision? A neutral reference is a critically important input in making use of a mean-variance optimization model, and an equilib-

Our approach distinguishes betwveen the views of the investor and the expected returns that

29

30

Table I Historical Excess Returns, January 1975-August 1991*

| Germany                       | France                        | Japan                         | UK                            | US.                           | Canada                        | Australia                     |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Total Mean Excess Return      | Total Mean Excess Return      | Total Mean Excess Return      | Total Mean Excess Return      | Total Mean Excess Return      | Total Mean Excess Return      | Total Mean Excess Return      |
| Currencies                    | -20.8                         | 3.2                           | 23.3                          | 13.4                          | 12.6                          | 3.0                           |
| Bonds 15.3                    | -2.3                          | 42.3                          | 21.4                          | -4.9                          | -22.8                         | -13.1                         |
| Equities 112.9                | 117.0                         | 223.0                         | 291.3                         | 130.1                         | 16.7                          | 107.8                         |
| Annualized Mean Excess Return | Annualized Mean Excess Return | Annualized Mean Excess Return | Annualized Mean Excess Return | Annualized Mean Excess Return | Annualized Mean Excess Return | Annualized Mean Excess Return |
| Currencies                    | -1.4                          | 0.2                           | 1.3                           | 0.8                           | 0.7                           | 0.2                           |
| Bonds 0.9                     | -0.1                          | 2.1                           | 1.2                           | -0.3                          | -1.5                          | -0.8                          |
| Equities 4.7                  | 4.8                           | 7.3                           | 8.6                           | 5.2                           | 0.9                           | 4.5                           |
| Annualized Standard Deviation | Annualized Standard Deviation | Annualized Standard Deviation | Annualized Standard Deviation | Annualized Standard Deviation | Annualized Standard Deviation | Annualized Standard Deviation |
| Currencies                    | 12.1                          | 11.7                          | 12.3                          | 11.9                          | 4.7                           | 10.3                          |
| Bonds 4.5                     | 4.5                           | 6.5                           | 9.9                           | 6.8                           | 7.8                           | 5.5                           |
| Equities 18.3                 | 22.2                          | 17.8                          | 24.7                          | 16.1                          | 18.3                          | 21.9                          |

tions that bear no obvious relation to the expected excess return assumptions. When we constrain shorting, we have positive weights in only two of the 14 potential assets. These portfolios are typical of those generated by standard optimization models.

* Bond and equity returns in U.S. dollars, currency hedged and in exc offered rate (LIBOR); returns on currencies are in excess of the one-month forward rates.

rium provides the appropriate neutral reference. Most of the time investors have viewsfeelings that some assets or currencies are overvalued or undervalued at current market prices. An asset allocation model can help them to apply those views to their advantage. But it is unrealistic to expect an investor to be able to state exact expected excess returns for every asset and currency. The equilibrium, however, can provide the investor an appropriate point of reference.

Suppose, for example, that an investor has no views. How then, can he define his optimal portfolio? Answering this question demonstrates the usefulness of the equilibrium risk premium.

In considering this question, and others throughout this article, we use historical data on global equities, bonds and currencies. We use a seven-country model with monthly returns for the United States, Japan, Germany, France, the United Kingdom, Canada and Australia from January 1975 through August 1991.4

Table I presents the means and standard deviations of excess returns and Table II the correlations. All the results in this article are given from a U.S. dollar perspective; use of other currencies would give similar results.5

Of course, besides equilibrium risk premiums, there are several other naive approaches investors might use to construct an optimal portfolio when they have no views about assets or currencies. We examine some of these-the historical average approach, the equal mean approach and the risk-adjusted equal mean approach-below.

The use of past excess returns to represent a "neutral" set of views is equivalent to assuming that the constant portfolio weights that would have performed best historically are in some sense neutral. In reality, of course, they are not neutral at all, but rather are a very special set of weights that go short assets that have done poorly and go long assets that have done well in the particular historical period.

## Equal Means

## Historical Averages

The historical average approach assumes, as a neutral reference, that excess returns will equal their historical averages. The problem with this approach is that historical means provide very poor forecasts of future returns. For example, Table I shows many negative values. Table III shows what happens when we use such returns as expected excess return assumptions. We may optimize expected returns for each level of risk to get a frontier of optimal portfolios. The table illustrates the frontiers with the portfolios that have 10.7% risk, with and without shorting constraints.6

We can make a number of points about these "optimal" portfolios. First, they illustrate what we mean when we claim that standard mean-variance optimization models often generate unreasonable portfolios. The portfolio that does not constrain against shorting has many large long and short posi-

The investor might hope that assuming equal means for returns across all countries for each asset class would result in an appropriate neutral reference. Table IV gives an example of the optimal portfolio for this type of analysis. Again, we get an unreasonable portfolio.7

Of course, one problem with this approach is that equal expected excess returns do not compensate investors appropriately for the different levels of risk in assets of different countries. Investors diversify globally to reduce risk. Everything else being equal, they prefer assets whose returns are less volatile and less correlated with those of other assets.

Although such preferences are obvious, it is perhaps surprising how unbalanced the optimal portfolio weights can be, as Table IV illustrates, when we take "everything else being equal" to such a literal extreme. With no constraints, the largest position is short Australian bonds.

## Risk-Adjusted Equal Means

Our third naive approach to defining a neutral reference point is to assume that bonds and equities have the same expected excess return per unit of risk, where the

Table II Historical Correlations of Excess Returns, January 1975-August 1991

|               |           |            | France     | France     | France   | Japan    | Japan   | Japan    |
|---------------|-----------|------------|------------|------------|----------|----------|---------|----------|
| Equities      | Bonds     | Currency   | Equities   | Bonds      | Currency | Equities | Bonds   | Currency |
| Germany       |           |            |            |            |          |          |         |          |
| Equities 1.00 |           |            |            |            |          |          |         |          |
| Bonds 0.28    | 1.00      |            |            |            |          |          |         |          |
| Currency      | 0.02 0.36 | 1.00       |            |            |          |          |         |          |
| France        |           |            |            |            |          |          |         |          |
| Equities      | 0.52 0.17 | 0.03       | 1.00       |            |          |          |         |          |
| Bonds         | 0.23 0.46 | 0.15       | 0.36       | 1.00       |          |          |         |          |
| Currency      | 0.03      | 0.33 0.92  | 0.08       | 0.15       | 1.00     |          |         |          |
| Japan         |           |            |            |            |          |          |         |          |
| Equities      | 0.37      | 0.15 0.05  | 0.42       | 0.23       | 0.04     | 1.00     |         |          |
| Bonds         | 0.10 0.48 | 0.27       | 0.11       | 0.31       | 0.21     | 0.35     | 1.00    |          |
| Currency      | 0.01      | 0.21       | 0.62       | 0.10 0.19  | 0.62     | 0.18     | 0.45    | 1.00     |
| UK            |           |            |            |            |          |          |         |          |
| Equities      | 0.42      | 0.20       | -0.01 0.50 | 0.21       | 0.04     | 0.37     | 0.09    | 0.04     |
| Bonds         | 0.14 0.36 | 0.09       | 0.20       | 0.31       | 0.09     | 0.20     | 0.33    | 0.19     |
| Currency      | 0.02      | 0.22       | 0.66       | 0.05 0.05  | 0.66     | 0.06     | 0.24    | 0.54     |
| Us            |           |            |            |            |          |          |         |          |
| Equities      | 0.43      | 0.23 0.03  | 0.52       | 0.21       | 0.06     | 0.41     | 0.12    | -0.02    |
| Bonds         | 0.17 0.50 | 0.26       | 0.10       | 0.33       | 0.22     | 0.11     | 0.28    | 0.18     |
| Canada        |           |            |            |            |          |          |         |          |
| Equities      | 0.33      | 0.16 0.05  | 0.48       | 0.04       | 0.09     | 0.33     | 0.02    | 0.04     |
| Bonds         | 0.13 0.49 | 0.24       | 0.10       | 0.35       | 0.21     | 0.14     | 0.33    | 0.22     |
| Currency      | 0.05      | 0.14       | 0.11       | 0.10 0.04  | 0.10     | 0.12     | 0.05    | 0.06     |
| Australia     |           |            |            |            |          |          |         |          |
| Equities      | 0.34      | 0.07 -0.00 | 0.39       | 0.07       | 0.05     | 0.25     | -0.02   | 0.12     |
| Bonds         | 0.24 0.19 | 0.09       | 0.04       | 0.16       | 0.08     | 0.12     | 0.16    | 0.09     |
| Currency      | -0.01     | 0.05       | 0.25       | 0.07 -0.03 | 0.29     | 0.05     | 0.10    | 0.27     |

|           | United Kingdom   | United Kingdom   | United Kingdom   | United    | United   | States   | States   | States   | Australia   | Australia   |
|-----------|------------------|------------------|------------------|-----------|----------|----------|----------|----------|-------------|-------------|
|           | Equities         | Bonds            | Currency         | Equities  | Bonds    | Equities | Bonds    | Currency | Equities    | Bonds       |
| UK        |                  |                  |                  |           |          |          |          |          |             |             |
| Equities  | 1.00             |                  |                  |           |          |          |          |          |             |             |
| Bonds     | 0.47             | 1.00             |                  |           |          |          |          |          |             |             |
| Currency  |                  | 0.06 0.27        | 1.00             |           |          |          |          |          |             |             |
| US.       |                  |                  |                  |           |          |          |          |          |             |             |
| Equities  | 0.58             | 0.23             | -0.02            | 1.00      |          |          |          |          |             |             |
| Bonds     | 0.12             | 0.28             | 0.18             | 0.32      | 1.00     |          |          |          |             |             |
| Canada    |                  |                  |                  |           |          |          |          |          |             |             |
| Equities  |                  | 0.56 0.27        | 0.11             | 0.74      | 0.18     | 1.00     |          |          |             |             |
| Bonds     | 0.18             | 0.40             | 0.25             | 0.31      | 0.82     | 0.23     | 1.00     |          |             |             |
| Currency  |                  | 0.14             | 0.13             | 0.09 0.24 | 0.15     | 0.32     | 0.24     | 1.00     |             |             |
| Australia |                  |                  |                  |           |          |          |          |          |             |             |
| Equities  |                  | 0.50             | 0.20 0.15        | 0.48      | -0.05    | 0.61     | 0.02     | 0.18     | 1.00        |             |
| Bonds     | 0.17             | 0.17             | 0.09             | 0.24      | 0.20     | 0.21     | 0.18     | 0.13     | 0.37        | 1.00        |
| Currency  |                  | 0.06             | 0.05             | 0.27 0.07 | -0.00    | 0.19     | 0.04     | 0.28     | 0.27        | 0.20        |

risk measure is simply the volatility of asset returns. Currencies in this case are assumed to have no excess return. Table V shows the optimal portfolio for this case.

Now we have incorporated volatilities, but the portfolio behavior is no better. One problem with this approach is that it hasn't taken the correlations of the asset returns into account. But there is another problem as well-perhaps more subtle, but also more serious.

This approach, and the others we have so far used, are based on what might be called the "demand for assets" side of the equation-that is, historical returns and risk measures. The problem with such approaches is obvious

Table III Optimal Portfolios Based on Historical Average Approach

|                                          | Germany                                  | France                                   | Japan                                    | UK                                       | US.                                      | Canada                                   | Australia                                |
|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|
| Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            |
| Currency Exposure (%)                    | -78.7                                    | 46.5                                     | 15.5                                     |                                          | 28.6                                     | 65.0                                     | -5.2                                     |
| Bonds (%)                                | 30.4                                     | -40.7                                    | 40.4                                     | -1.4                                     | 54.5                                     | -95.7                                    | -52.5                                    |
| Equities                                 | (%) 4.4                                  | -4.4                                     | 15.5                                     | 13.3                                     | 44.0                                     | -44.2                                    | 9.0                                      |
| With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets |
| Currency Exposure (%)                    | -160.0                                   | 115.2                                    |                                          | 18.0                                     | 23.7                                     | 77.8                                     | -13.8                                    |
| Bonds                                    | (%) 7.6                                  | 0.0                                      | 88.8                                     | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      |
| Equities                                 | (%) 0.0                                  | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      |

when we bring in the supply side of the market.

The equilibrium degree of hedging-the "universal hedging constant"-depends on three averages-the average across countries of the mean return on the market portfolio of assets, the average across countries of the volatility of the world market portfolio, and the average across all pairs of countries of exchange rate volatility.

rency risk up to the point where the additional risk balances the expected return. Under certain simplifying assumptions, the percentage of foreign currency risk hedged will be the same for investors of different countriesgiving rise to the name "universal hedging" for this equilibrium.

It is difficult to pin down exactly the right value for the universal hedging constant, primarily because the risk premium on the market portfolio is a difficult number to estimate. Nevertheless, we feel that universal hedging values between 75% and 85% are reasonable. In our monthly data set, the former value corresponds to a risk premium of 5.9% on U.S. equities, while the latter corresponds to a risk premium of 9.8%. For this article, we will use

Table IV Optimal Portfolios Based on Equal Means

Suppose the market portfolio comprises two assets, with weights 80% and 20%. In a simple world, with identical investors all holding the same views and both assets having equal volatilities, everyone cannot hold equal weights of each asset. Prices and expected excess returns in such a world would have to adjust as the excess demand for one asset and excess supply of the other affect the market.

## The Equilibrium Approach

To us, the only sensible definition of neutral means is the set of expected returns that would "clear the market" if all investors had identical views. The concept of equilibrium in the context of a global portfolio of equities, bonds and currencies is similar, although currencies do raise a complicating question. How much currency hedging takes place in equilibrium? The answer is that, in a global equilibrium, investors worldwide will all want to take a small amount of currency risk.8

This result arises because of a curiosity known in the currency world as "Siegel's paradox." The basic idea is that, because investors in different countries measure returns in different units, each will gain some expected return by taking some currency risk. Investors will accept cur32

|                                          | Germany                                  | France                                   | Japan                                    | UK                                       | US.                                      | Canada                                   | Australia                                |
|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|
| Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            |
| Currency Exposure (%)                    | 14.5                                     | -12.6                                    | -0.9                                     |                                          | 4.4                                      | -18.7                                    | -2.1                                     |
| Bonds (%)                                | -11.6                                    | -1.8                                     |                                          | -10.8                                    | 13.9                                     | -18.9                                    | -32.7                                    |
| Equities                                 | (%) 21.4                                 | 4.2 -4.8                                 | 23.0                                     | -4.6                                     | 32.2                                     | 9.6                                      | 10.5                                     |
| With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets |
| Currency                                 | 14.3                                     | -11.2                                    | -4.5                                     |                                          | 0.2                                      | -25.9                                    | -2.0                                     |
| Bonds                                    | (%) 0.0                                  | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      |
| Equities                                 | (%) 17.5                                 | 0.0                                      | 22.1                                     | 0.0                                      | 27.0                                     | 8.2                                      | 7.3                                      |

Table V Optimal Portfolios Based on Equal Risk-Adjusted Means

|                                          | Germany                                  | France                                   | Japan                                    | UK                                       | US.                                      | Canada                                   | Australia                                |
|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|
| Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            | Unconstrained                            |
| Currency Exposure (%)                    | 5.6                                      | 11.3                                     | -28.6                                    |                                          | -20.3                                    | -50.9                                    | -4.9                                     |
| Bonds (%)                                | -23.9                                    | 12.6                                     | 54.0                                     | 20.8                                     | 23.1                                     | 37.8                                     | 15.6                                     |
| Equities                                 | (%) 9.9                                  | 8.5                                      | 12.4                                     | -0.3                                     | -14.1                                    | 13.2                                     | 20.1                                     |
| With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets |
| Currency Exposure (%)                    | 21.7                                     | -8.9                                     | -14.0                                    |                                          | -12.2                                    | -47.9                                    | -6.7                                     |
| Bonds                                    | 0.0                                      | 0.0                                      | 0.0                                      | 7.8                                      | 0.0                                      | 19.3                                     | 0.0                                      |
| Equities                                 | (%) (%) 11.1                             | 9.4                                      | 19.2                                     | 6.0                                      | 0.0                                      | 7.6                                      | 19.5                                     |

Table VI Equilibrium Risk Premiums (% annualized excess returns)

|            | Germany   |   France |   Japan |    UK |   US. |   Canada |   Australia |
|------------|-----------|----------|---------|-------|-------|----------|-------------|
| Currencies |           |     1.01 |    1.1  |  1.4  |  0.91 |     0.6  |        0.63 |
| Bonds      | 2.29      |     2.23 |    2.88 |  3.28 |  1.87 |     2.54 |        1.74 |
| Equities   | 6.27      |     8.48 |    8.72 | 10.27 |  7.32 |     7.28 |        6.45 |

an equilibrium value for currency hedging of 80%. Table VI gives the equilibrium risk premiums for all assets, given this value of the universal hedging constant.9

Consider what happens when we adopt these equilibrium risk premiums as our neutral means when we have no views. Table VII shows the optimal portfolio. It is simply the market-capitalization portfolio with 80% of the currency risk hedged. Other portfolios on the frontier with different levels of risk would correspond to combinations of risk-free borrowing or lending plus more or less of this portfolio.

between investor views on the one hand and a complete set of expected excess returns for all assets on the other-is not usually recognized. In our approach, views represent the subjective feelings of the investor about relative values offered in different markets.10 If an investor does not have a view about a given market, he should not have to state one. And if some of his views are more strongly held than others, he should be able to express the differences.

By itself, the equilibrium concept is interesting but not particularly useful. Its real value is to provide a neutral framework the investor can adjust according to his own views, optimization objectives and constraints.

## Expressing Views

Investors trying to use quantitative asset allocation models must translate their views into a complete set of expected excess returns on assets that can be used as a basis for portfolio optimization. As we will show here, the problem is that optimal portfolio weights from a mean-variance model are incredibly sensitive to minor changes in expected excess returns. The advantage of incorporating a global equilibrium will become apparent when we show how to combine it with an investor's views to generate well-behaved portfolios, without requiring the investor to express a complete set of expected excess returns.

We should emphasize that the distinction we are making

To see why this is so important, we start by illustrating the extreme sensitivity of portfolio weights to the expected excess returns and the inability of investors to express views directly as a complete set of expected returns. We have already seen how difficult it can be simply to translate no views into a set of expected excess returns that will not lead an asset allocation model to produce an unreasonable portfolio. But suppose that the investor has already solved that problem, using equilibrium risk premiums as the neutral means. He is comfortable with a portfolio that has market capitalization weights, 80% hedged. Consider what can happen when this investor now tries to express one simple, extremely modest view.

Most views are relative. For example, the investor may feel one market will outperform another. Or he may feel bullish (above neutral) or bearish (below neutral) about a market. As we will show, the equilibrium allows the investor to express his views this way, instead of as a set of expected excess returns.

Suppose the investor's view is that, over the next three months, the economic recovery in the United States will be weak and bonds will perform relatively well and equities poorly. The investor's view is not very strong, and he quantifies it by assuming that, over the next three months, the U.S. benchmark bond yield will drop 1 basis point rather than rise

Table VII Equilibrium Optimal Portfolio

|          | Germany   |   France |   Japan |   UK |   US. |   Canada |   Australia |
|----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency |           |      1.1 |     0.9 |  5.9 |   2   |      0.6 |         0.3 |
| Bonds    | (%) 2.9   |      1.9 |     6   |  1.8 |  16.3 |      1.4 |         0.3 |
| Equities | (%) 2.6   |      2.4 |    23.7 |  8.3 |  29.7 |      1.6 |         1.1 |

Table VIII Optimal Portfolios Based on a Moderate View

|                                          | Germany                                  | France                                   | Japan                                    | UK                                       | US.                                      | Canada                                   | Australia                                |
|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|
| Unconstrained                            |                                          |                                          |                                          |                                          |                                          |                                          |                                          |
| Currency Exposure (%)                    | -1.3                                     | 8.3                                      |                                          | -3.3                                     | -6.4                                     | 8.5                                      | -1.9                                     |
| Bonds (%)                                | -13.6                                    | 6.4                                      | 15.0                                     | -3.3                                     | 112.9                                    | -42.4                                    | 0.7                                      |
| Equities (%)                             | 3.7                                      | 6.3                                      | 27.2                                     | 14.5                                     | -30.6                                    | 24.8                                     | 6.0                                      |
| With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets | With Constraints Against Shorting Assets |
| Currency Exposure (%)                    | 2.3                                      | 4.3                                      | 5.0                                      |                                          | -3.0                                     | 9.2                                      | -0.6                                     |
| Bonds (%)                                | 0.0                                      | 0.0                                      | 0.0                                      | 0.0                                      | 35.7                                     | 0.0                                      | 0.0                                      |
| Equities (%)                             | 2.6                                      | 5.3                                      | 28.3                                     | 13.6                                     | 0.0                                      | 13.1                                     | 1.5                                      |

1 basis point, as is consistent with the equilibrium risk premium.11 Similarly, the investor expects U.S. share prices to rise only 2.7% over the next three months, rather than to rise the 3.3% consistent with the equilibrium view.

To implement the asset allocation optimization, the investor starts with expected excess returns equal to the equilibrium risk premiums and adjusts them as follows. He moves the annualized expected excess returns on U.S. bonds up by 0.8 percentage points and the expected excess returns on U.S. equities down by 2.5 percentage points. All other expected excess returns remain unchanged. Table VIII shows the optimal portfolio, given this view.

Note the remarkable effect of this very modest change in expected excess returns. The portfolio weights change in dramatic and largely inexplicable ways. The optimal portfolio weights do shift out of U.S. equity into U.S. bonds, as might be expected, but the model also suggests shorting Canadian and German bonds. The lack of apparent connection between the view the investor is attempting to express and the optimal portfolio the model generates is a pervasive problem with standard mean-variance optimization. It arises because there is a complex interaction between expected excess returns and the volatilities and correlations used in measuring risk.

## Combining Investor Views with Market Equilibrium

How our approach translates a few views into expected excess returns for all assets is one of its more complex features, but also one of its most innovative. Here is the intuition behind our approach.

1. We believe there are two distinct sources of information about future excess returns-investor views and market equilibrium.
2. We assume that both sources of information are uncertain and are best expressed as probability distributions.
3. We choose expected excess returns that are as consistent as possible with both sources of information.

The above description captures the basic idea, but the implementation of the approach can lead to some novel insights. We will now show how a relative view about two assets can influence the expected excess return on a third asset.12

## Three-Asset Example

Let us first work through a very simple example of our approach. After this illustration, we will apply it in the context of our sevencountry model. Suppose we know the true structure of a world that has just three assets, A, B and C. The excess return for each of these assets is known to be generated by an equilibrium risk premium plus four sources of risk-a common factor and independent shocks to each of the three assets. We can express this model as follows:

RA = 'TA + YAZ + VA)

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

where:

are a function of the equilibrium risk premiums, the expected value of the common factor, and the expected values of the independent shocks to each asset. For example, the expected excess return of asset A, which we write as E[RA], is given by:

## E[RA] = 7TA + yAE[Z] + E[vj.

We are not assuming that the world is in equilibrium (i.e., that E[Z] and the E[vi]s are equal to zero). We do assume that the mean, E[RA], is itself an unobservable random variable whose distribution is centered at the equilibrium risk premium. Our uncertainty about E[RA] is due to our uncertainty about E[Z] and the E[vi]s. Furthermore, we assume the degree of uncertainty about E[Z] and the E[vi]s is proportional to the volatilities of Z and the vis themselves.

This implies that E[RA] is distributed with a covariance structure proportional to E. We will refer to this covariance matrix of the expected excess returns as rY. Because the uncertainty in the mean is much smaller than the uncertainty in the return itself, r will be close to zero. The equilibrium risk premiums together with rX determine the equilibrium distribution for expected excess returns. We assume this information is known to all; it is not a function of the circumstances of any individual investor.

- R, = the excess return on the ith asset,
- ,wi = the equilibrium risk premium on the ith asset,
- yi = the impact on the ith asset of Z,
- Z = the common factor, and
- vi = the independent shock to the ith asset.

In this world, the covariance matrix, E, of asset excess returns is determined by the relative impacts of the common factor and the independent shocks. The expected excess returns of the assets

In addition, we assume that each investor provides additional information about expected excess returns in the form of views. For example, one type of view is a statement of the form: "I expect asset A to outperform asset B by Q," where Q is a given value.

We interpret such a view to mean that the investor has subjective information about the future returns of A relative to B. One way we think about representing that information is to act as if we had a summary statistic from a sample of data drawn from the distribu-

Table IX Expected Excess Annualized Percentage Returns Combining Investor Views With Equilibrium

|            | Germany   |   France |   Japan |   UK |   US |   Canada |   Australia |
|------------|-----------|----------|---------|------|------|----------|-------------|
| Currencies |           |     1.32 |    1.28 | 1.73 | 1.22 |     0.44 |        0.47 |
| Bonds      | 2.69      |     2.39 |    3.29 | 3.4  | 2.39 |     2.7  |        1.35 |
| Equities   | 5.28      |     6.42 |    7.71 | 7.83 | 4.39 |     4.58 |        3.86 |

tion of future returns, data in which all we were able to observe is the difference between the returns of A and B. Alternatively, we can express the view directly as a probability distribution for the difference between the means of the excess returns of A and B. It doesn't matter which of these approaches we use to think about our views; in the end we get the same result.

the means of the random components.

In both approaches, though, we need a measure of the investor's confidence in his views. We use this measure to determine how much weight to give to the view when combining it with the equilibrium. We can think of this degree of confidence as determining, in the first case, the number of observations that we have from the distribution of future returns or as determining, in the second, the standard deviation of the probability distribution.

We have the equilibrium distribution for E[R], which is given by Normal (w, rY,), where w = {WTA, 7B' 7r} We wish to calculate a conditional distribution for the expected returns, subject to the restriction that the expected returns satisfy the linear restriction E[RA1 - E[RB] = Q. We can write this restriction as a linear equation in the expected returns:13

In the more general case where we are not 100% confident, we can think of a view as representing a fixed number of observations drawn from the distribution of future returns. In this case, we follow the "mixed estimation" strategy described in Theil.14 Alternatively, we can think of the view as directly reflecting a subjective distribution for the expected excess returns. In this case, we use the Black-Litterman approach, given in the appendix.15 The formula for the expected excess returns vector is the same from either perspective.

<!-- formula-not-decoded -->

where P is the vector [1, -1, 0O.

The conditional normal distribution has the following mean:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

In our example, consider the limiting case: The investor is 100% sure of his view. We might think of this as the case where we have an unbounded number of observations from the distribution of future returns, and where the average value of RA - RB from these data is Q. In this special case, we can represent the view as a linear restriction on the expected excess returns-i.e., E[RA] - E[RBI = Q.

which is the solution to the problem of minimizing

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

For the special case of 100% confidence in a view, we use this conditional mean as our vector of expected excess returns.

In either approach, we assume that the view can be summarized by a statement of the form P*E[RI' = Q + s,where PandQ are given and e is an unobservable, normally distributed random variable with mean 0 and variance fl. fl represents the uncertainty in the view. In the limit, as Q goes to zero, the resulting mean converges to the conditional mean described above.

When there is more than one view, the vector of views can be represented by P * E[R]' = Q + , where we now interpret P as a matrix, and e is a normally distributed random vector with mean 0 and diagonal covariance matrix fQ. A diagonal fl corresponds to the assumption that the views represent independent draws from the future distribution of returns, or that the deviations of expected returns from the means of the distribution representing each view are independent, depending on which approach is used to think about subjective views. The appendix

Table X Optimal Portfolio Combining Investor Views With Equilibrium

|          | Germany   |   France |   Japan |   UK |   US. |   Canada |   Australia |
|----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency |           |      1.4 |     1.1 |  7.4 |   2.5 |      0.8 |         0.3 |
| Bonds    | (%) 3.6   |      2.4 |     7.5 |  2.3 |  67   |      1.7 |         0.3 |
| Equities | (%) 3.3   |      2.9 |    29.5 | 10.3 |   3.3 |      2   |         1.4 |

In this special case, we can compute the distribution of E[R] = {E[R,j, E[RB], E[RJ} conditional on the equilibrium and this information. This is a relatively straightforward problem from multivariate statistics. To simplify, assume a normal distribution for

36

Table XI Economists' Views

|                                     | Germany    |        | France     | Japan UK    | US       | Canada   | Australia   |
|-------------------------------------|------------|--------|------------|-------------|----------|----------|-------------|
| Currencies July 31, 1991            |            |        |            |             |          |          |             |
| Current                             | Spot Rates | 1.743  | 5.928      | 137.3       | 1.688    | 1.151    | 1.285       |
| Three-Month Horizon Expected Future | Spot       | 1.790  | 6.050      | 141.0 1.640 | 1.000    | 1.156    | 1.324       |
| Annualized Expected Excess          | Returns    | -7.48  | -4.61      | -8.85       | -6.16    | 0.77     | -8.14       |
| Interest Rates July 31, 1991        |            |        |            |             |          |          |             |
| Benchmark                           | Bond       | Yields | 8.7        | 9.3 6.6     | 10.2     | 8.2 9.9  | 11.0        |
| Three-Month Horizon Expected        | Future     | Yields | 8.8 9.5    | 6.5         | 10.1 8.4 | 10.1     | 10.8        |
| Annualized Expected Excess          | Returns    | -3.31  | -5.31 1.78 | 1.66        | -3.03    | -3.48    | 5.68        |

gives the formula for the expected excess returns that combine views with equilibrium in the general case.

Now consider our example, in which asset correlations result from the impact of one common factor. In general, we will not know the impacts of the factor on the assets-that is, the values of yA, yB and yYc But suppose the unknown values are [3, 1, 2]. Suppose further that the independent shocks are small, so that the assets are highly correlated with volatilities approximately in the ratios 3:1:2.

Suppose, for example, the covariance matrix is as follows:

| [9.1 3.0   |   6.0 |
|------------|-------|
| 3.0 1.1    |   2   |
| 6.0 2.0    |   4.1 |

exceeds that of B by more than it does in equilibrium. From this, we clearly ought to impute that a shock to the common factor is the most likely reason A will outperform B. If so, C ought to perform better than equilibrium as well. The conditional mean in this case is [3.9, 1.9, 2.9]. Indeed, the investor's view of A relative to B has raised the expected return on C by 1.9 percentage points.

own independent shock. Although we should impute some change in the factor from the higher return of A relative to B, the impact on C should be less than in the previous case.

But now suppose the independent shocks have a much larger impact than the common factor. Let the I matrix be as follows:

|   19.0 |   3.0 | 6.0   |
|--------|-------|-------|
|      3 |    11 | 2.0   |
|      6 |     2 | 14.0] |

Suppose the equilibrium risk premiums are again given by [1, 1, 1]. Now assume the investor expects that A will outperform B by 2%.

Assume also, for simplicity, that the percentage equilibrium risk premiums are equal-for example, [1, 1, 1]. There is a set of market capitalizations for which that is the case.

This time, more than half of the volatility of A is associated with its

In this case, the conditional mean is [2.3, 0.3, 1.3]. Here the implied effect of the common-factor shock on asset C is lower than in the previous case. We may attribute most of the outperformance of A relative to B to the independent shocks; indeed, the implication for E[RB] is negative relative to equilibrium. The impact of the independent shock to B is expected to dominate, even though the contribution of the common factor to asset B is positive.

Note that we can identify the impact of the common factor only if we assume that we know the true structure that generated the covariance matrix of returns. That is true here, but it will not be true in general. The computation of the conditional mean, however, does

Table XII Optimal (Unconstrained) Portfolio Based on Economists' Views

|           | Germany   |   France | Japan   | UK   |    US |   Canada |   Australia |
|-----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency  | 16.3      |     68.8 | -35.2   |      | -12.7 |     29.7 |       -51.4 |
| Bonds (%) | 34.5      |    -65.4 | 79.2    | 16.9 |   3.3 |    -22.7 |       108.3 |
| Equities  | (%)       |     -2.2 | 0.6 6.6 | 0.7  |   3.6 |      5.2 |         0.5 |

Now consider what happens when the investor expects A to outperform B by 2%. In this example, virtually all of the volatility of the assets is associated with movements in the common factor, and the expected return of A

Table XIII Optimal Portfolio With Less Confidence in the Economists' Views

|           | Germany   |   France |   Japan | UK   |   US. |   Canada |   Australia |
|-----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency  | -12.9     |     -3.5 |   -10   |      |  -6.9 |     -0.4 |       -17.9 |
| Bonds (%) | -3.9      |    -21   |    19.6 | 2.6  |   7.3 |    -13.6 |        42.4 |
| Equities  | (%) 0.8   |      2.2 |    24.7 | 7.1  |  26.6 |      4.2 |         1.2 |

not depend on this special knowledge, but only on the covariance matrix of returns.

Finally, let's look at the case where the investor has less confidence in his view. We might say (E[RA] - E[RB]) has a mean of 2 and a variance of 1, and the covariance matrix of returns is, as it was originally:

only the returns to U.S. bonds and U.S. equities, holding fixed all other expected excess returns. Another difference is that here we specify a differential of means, letting the equilibrium determine the actual levels of means; above we had to specify the levels directly.

|   [9.1 |   3.0 | 6.0   |
|--------|-------|-------|
|      3 |   1.1 | 2.0   |
|      6 |   2   | 4.1]  |

In this example, however, the conditional mean is based on an uncertain view. Using the formula given in the appendix, we find that the conditional mean is given by:

<!-- formula-not-decoded -->

Because the investor has less confidence in his view, the expected relative return of 2% for A - B is reduced to a value of 1.6, which is closer to the equilibrium value of 0. There will also be a smaller effect of the common factor on the third asset because of the uncertainty of the view.

## Seven-Country Example

Now we will attempt to apply our view that bad news about the U.S. economy will cause U.S. bonds to outperform U.S. stocks to the actual data. The critical difference between our approach here and our earlier experiment that generated Table VIII is that here we say something about expected returns on U.S. bonds versus U.S. equities and we allow all other expected excess returns to adjust accordingly. Before we adjusted

Table IX shows the complete set of expected excess returns when we put 100% confidence in a view that the differential of expected excess returns of U.S. equities over bonds will be 2.0 percentage points below the equilibrium differential of 5.5 percentage points. Table X shows the optimal portfolio associated with this view.

These results contrast with the inexplicable results we saw earlier. We see here a balanced portfolio in which the weights have tilted away from market capitalizations toward U.S. bonds and away from U.S. equities. We now obtain a portfolio that we consider reasonable, given our view.

## Controlling the Balance of a Portfolio

In the previous section, we illustrated how our approach allows us to express a view that U.S. bonds will outperform U.S. equities, in a way that leads to a wellbehaved optimal portfolio that expresses that view. In this sec- tion we focus more specifically on the concept of a "balanced" portfolio and show an additional feature of our approach: Changes in the "confidence" in views can be used to control the balance of the optimal portfolio.

We start by illustrating what happens when we put a set of stronger views, shown in Table XI, into our model. These happen to have been the short-term interest rate and exchange rate views expressed by Goldman Sachs economists on July 31, 1991.16 We put 100% confidence in these views, solve for the expected excess returns on all assets, and find the optimal portfolio, shown in Table XII. Given such strong views on so many assets, and optimizing without constraints, we generate a rather extreme portfolio.

Analysts have tried a number of approaches to ameliorate this problem. Some put constraints on many of the asset weights. We resist using such artificial constraints. When asset weights run up against constraints, the portfolio optimization no longer balances return and risk across all assets.

Others specify a benchmark portfolio and limit the risk relative to the benchmark until a reasonably balanced portfolio is obtained. This makes sense if the objective of the optimization is to manage the portfolio relative to a benchmark. We are uncomfortable when it is used simply to make the model better behaved.

An alternate response when the optimal portfolio seems too extreme is to consider reducing the confidence expressed in some or

Table XIV Optimal Portfolio With Less Confidence in Certain Views

|           | Germany   |   France | Japan   |   UK |   US. |   Canada |   Australia |
|-----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency  | -10.0     |     -0.4 |         | -4.8 |  -2.8 |     -6.2 |        -7.8 |
| Bonds (%) | -10.3     |    -34.3 | 25.5    |  1.6 |  22.9 |     -2.4 |        28.1 |
| Equities  | (%) 0.1   |      2.3 | 25.9    |  7   |  26.3 |      6   |         1.3 |

LU  ax

38

Table XV Alternative Domestic-Weighted Benchmark Portfolio

|          | Germany   | France   |   Japan |   UK |   US. |   Canada |   Australia |
|----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency |           | 1.5      |     1.5 |    7 |     3 |        2 |           0 |
| Bonds    | (%) 0.5   | 0.5      |     2   |    1 |    30 |        1 |           0 |
| Equities | (%)       | 1.0 1.0  |     5   |    2 |    55 |        1 |           0 |

all of the views. Table XIII shows the optimal portfolio that results when we lower the confidence in all of our views. By putting less confidence in our views, we generate a set of expected excess returns that more strongly reflect equilibrium. This pulls the optimal portfolio weights toward a more balanced position.

many. These are not the biggest yield changes that we expect, but they are the forecasts that we most strongly want to represent in our portfolio. We put less confidence in our views of interest rate moves in the United States and Australia.

We define balance as a measure of how similar a portfolio is to the global equilibrium portfolio-that is, the market-capitalization portfolio with 80% of the currency risk hedged. The distance measure we use is the volatility of the difference between the returns on the two portfolios.

We find this property of balance to be a useful supplement to the standard measures of portfolio optimization, expected return and risk. In our approach, for any given level of risk there will be a continuum of portfolios that maximize expected return depending on the relative levels of confidence that are expressed in the views. The less confidence the investor has, the more balanced his portfolio will be.

Suppose an investor does not have equal confidence in all his views. If the investor is willing to rank the relative confidence levels of his different views, then he can generate an even more powerful result. In this case, the model will move away from his less strongly held views more quickly than from his more strongly held ones.

We have specified higher confidence in our view of yield declines in the United Kingdom and yield increases in France and Ger-

When we put equal confidence in our views, we obtained the optimal portfolio shown in Table XIII. The view that dominated that portfolio was the interest rate decline in Australia. Now, when we put less than 100% confidence in our views, we have relatively more confidence in some views than in others. Table XIV shows the optimal portfolio for this case.

## Benchmarks

One of the most important, but often overlooked, influences on the asset allocation decision is the choice of the benchmark by which to measure risk. In meanvariance optimization, the objective is to maximize return per unit of portfolio risk. The investor's benchmark defines the point of origin for measuring this risk. In other words, it represents the minimum-risk portfolio.

invested in the domestic shortterm interest rate. In many cases, however, an alternative benchmark is called for.

Many portfolio managers are given an explicit performance benchmark, such as a marketcapitalization-weighted index. If an explicit performance benchmark exists, then the appropriate measure of risk for the purpose of portfolio optimization is the volatility of the tracking error of the portfolio vis-a-vis the benchmark. And for a manager funding a known set of liabilities, the appropriate benchmark portfolio represents the liabilities.

For many portfolio managers, the performance objective is less explicit, and the asset allocation decision is therefore more difficult. For example, a global equity portfolio manager may feel his objective is to perform in the top rankings of all global equity managers. Although he does not have an explicit performance benchmark, his risk is clearly related to the stance of his portfolio relative to the portfolios of his competitors.

Other examples are an overfunded pension plan or a university endowment where matching the measurable liability is only a small part of the total investment objective. In these types of situations, attempts to use quantitative approaches are often frustrated by the ambiguity of the investment objective.

In many investment problems, risk is measured as the volatility of the portfolio's excess returns. This is equivalent to having no benchmark, or to defining the benchmark as a portfolio 100%

When an explicit benchmark does not exist, two alternative approaches can be used. The first is to use the volatility of excess returns as the measure of risk. The second is to specify a "normal" portfolio, one that represents

Table XVI Current Portfolio Weights for Implied-View Analysis

|          | Germany   |   France |   Japan |   UK |   US. |   Canada |   Australia |
|----------|-----------|----------|---------|------|-------|----------|-------------|
| Currency |           |      4.4 |     3.4 |  2   |   2.2 |      2   |         5.5 |
| Bonds    | (%) 1.0   |      0.5 |     4.7 |  2.5 |  13   |      0.3 |         3.5 |
| Equities | (%) 3.4   |      2.9 |    22.3 | 10.2 |  32   |      1.7 |         2   |

Table XVII Annualized Expected Excess Returns Implied by a Given Portfolio

|                                                       | Germany                                               | France                                                | Japan                                                 | UK                                                    | US.                                                   | Canada                                                | Australia                                             |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark | Views Relative to the Market-Capitalization Benchmark |
| Currencies                                            |                                                       | 1.55                                                  | 1.82                                                  | -0.27                                                 | 1.22                                                  | 0.63                                                  | 2.45                                                  |
| Bonds                                                 | 0.30                                                  | -0.30                                                 | -0.58                                                 | 1.03                                                  | -0.13                                                 | -0.01                                                 | 1.22                                                  |
| Equities                                              | 2.82                                                  | 3.97                                                  | -0.30                                                 | 6.73                                                  | 4.15                                                  | 5.01                                                  | 5.88                                                  |
| Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     | Views Relative to the Domestic-Weighted Benchmark     |
| Currencies                                            |                                                       | 0.05                                                  | 0.20                                                  | 0.50                                                  | 0.54                                                  | 0.01                                                  | 0.90                                                  |
| Bonds                                                 | -0.01                                                 | 0.21                                                  | 0.72                                                  | 0.85                                                  | -1.45                                                 | -1.01                                                 | 0.18                                                  |
| Equities                                              | 2.24                                                  | 2.83                                                  | 5.24                                                  | 4.83                                                  | -1.49                                                 | 0.28                                                  | 2.38                                                  |

the desired allocation of assets in the absence of views. Such a portfolio might, for example, be designed with a higher-than-market weight for domestic assets in order to represent the domestic nature of liabilities without attempting to specify an explicit liability benchmark.

An equilibrium model can help in the design of a normal portfolio by quantifying some of the risk and return tradeoffs in the absence of views. The optimal portfolio in equilibrium is marketcapitalization-weighted and is 80% currency hedged. It has an expected excess return (using equilibrium risk premiums) of 5.7% and an annualized volatility of 10.7%.

A pension fund wishing to increase the domestic weight of its portfolio to 85% from the current market capitalization of 45%, and not wishing to hedge the currency risk of the remaining 15% in international markets, might consider an alternative portfolio such as the one shown in Table XV. The higher domestic weights lead to an annualized volatility 0.4 percentage points higher than and an expected excess return 30 basis points below those of the optimal portfolio. The pension fund may or may not feel that its preference for domestic concentration is worth those costs.

## Implied Views

Once an investor has established his objectives, an asset allocation model establishes a correspondence between views and optimal portfolios. Rather than treating a quantitative model as a black box, successful portfolio managers use a model to investigate the nature of this relationship. In particular, it is often useful to start an analysis by using a model to find the implied investor views for which an existing portfolio is optimal relative to a benchmark.

For example, we assume a portfolio manager has a portfolio with weights as shown in Table XVI. The weights, relative to those of his benchmark, define the directions of the investor's views. By assuming the investor's degree of risk aversion, we can find the expected excess returns for which the portfolio is optimal.

views of the portfolio shown in Table XVI, given that the benchmark is, alternatively, (1) a market-capitalization-weighted portfolio, 80% hedged, or (2) the domestic-weighted alternative shown in Table XV. Unless a portfolio manager has thought carefully about what his benchmark is and where his allocations are relative to it, and has conducted the type of analysis shown here, he may not have a clear idea of what views his portfolio represents.

## Quantifying the Benefits of Global Diversification

While most investors demonstrate a substantial bias toward domestic assets, many recent studies have documented a rapid growth in the international components of portfolios worldwide. It is perhaps not surprising, then, that investment advisers have started to question the traditional arguments that support global diversification. This has been particularly true in the United States, where global portfolios have tended to underperform domestic portfolios in recent years.

In this type of analysis, different benchmarks may imply very different views for a given portfolio. Table XVII shows the implied

Of course, what matters for investors is the prospective returns from international assets, and as noted in our earlier discussion of neutral views, the historical returns are of virtually no value in projecting future expected excess returns. Historical analyses continue to be used in this context simply because investment advisers argue there is nothing better

Table XVIII The Value of Global Diversification (expected excess returns in equilibrium at a constant 10.7% risk)

|                          | Domestic                 | Global                   | Basis-Point Difference   | Percentage Gain          |
|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|
| Wlthout Currency Hedging | Wlthout Currency Hedging | Wlthout Currency Hedging | Wlthout Currency Hedging | Wlthout Currency Hedging |
| Bonds                    | Only                     | 2.14                     | 2.63 49                  | 22.9                     |
| Equities                 | Only                     | 4.72                     | 5.48 76                  | 16.1                     |
| Bonds and                | Equities                 | 4.76                     | 5.50 74                  | 15.5                     |
| With Currency Hedging    | With Currency Hedging    | With Currency Hedging    | With Currency Hedging    | With Currency Hedging    |
| Bonds                    | Only                     | 2.14 3.20                | 106                      | 49.5                     |
| Equities                 | Only                     | 4.72                     | 5.56 84                  | 17.8                     |
| Bonds and                | Equities                 | 4.76                     | 5.61 85                  | 17.9                     |

40

to measure the value of global diversification.

We would suggest that there is something better. A reasonable measure of the value of global diversification is the degree to which allowing foreign assets into a portfolio raises the optimal portfolio frontier. A natural starting point for quantifying this value is to compute it based on the neutral views implied by a global CAPM equilibrium.

bond portfolio manager, both in absolute and percentage terms. The gains for an equity manager, or a portfolio manager with both bonds and equities, are also substantial, although much smaller as a percentage of the excess returns of the domestic portfolio. These results also appear to provide a justification for the common practice of bond portfolio managers to hedge currency risk and of equity portfolio managers not to hedge. In the absence of currency views, the gains to currency hedging are clearly more important in both absolute and relative terms for fixed income investors.

## Historical Simulations

It is natural to ask how a model such as ours would have performed in simulations. However, our approach does not, in itself, produce investment strategies. It requires a set of views, and any simulation is a test not only of the model but also of the strategy producing the views.

There are some limitations to using this measure. It assumes that there are no extra costs to international investment; thus relaxing the constraint against international investment cannot make the investor worse off. On the other hand, in measuring the value of global diversification this way, we are also assuming that markets are efficient and therefore we are neglecting to capture any value that an international portfolio manager might add through having informed views about these markets. We suspect that an important benefit of international investment that we are missing here is the freedom it gives the portfolio manager to take advantage of a larger number of opportunities to add value than are afforded by domestic markets alone.

We use the equilibrium concept here to calculate the value of global diversification for a bond portfolio, an equity portfolio and a portfolio containing both bonds and equities (in each case both with and without allowing currency hedging). We normalize the portfolio volatilities at 10.7%-the volatility of the market-capitalization-weighted portfolio, 80% hedged. Table XVIII shows the additional return available from including international assets relative to the optimal domestic portfolio with the same degree of risk.

What is clear from this table is that global diversification provides a substantial increase in expected return for the domestic

One strategy that is fairly well known in the investment world, and that has performed quite well in recent years, is to invest funds in high-yielding currencies. Below, we show how a quantitative model such as ours can be used to optimize such a strategy. In particular, we will compare the historical performance of a strategy of investing in high-yielding currencies with two other strategies-(1) investing in the bonds of countries with high bond yields and (2) investing in the equities of countries with high ratios of dividend yield to bond yield.

Our purpose is to illustrate how a quantitative approach can be used to make a useful comparison of alternative investment strategies. We are not trying to promote or justify a particular strategy. We have chosen to focus on these three primarily because they are simple, relatively comparable, and representative of standard investment approaches.

Our simulations of all three strategies use the same basic methodology, the same data and the same underlying securities. The strategies differ in the sources of views about excess returns and in the assets to which those views are applied. All the simulations use our approach of adjusting expected excess returns away from the global equilibrium as a function of investor views.

In each of the simulations, we test a strategy by performing the following steps. Starting in July 1981 and continuing each month for the next 10 years, we use data up to that point in time to estimate a covariance matrix of returns on equities, bonds and currencies. We compute the equilibrium risk premiums, add views according to the particular strategy, and calculate the set of expected excess returns for all securities based on combining views with equilibrium.

We then optimize the equity, bond and currency weights for a given level of risk with no constraints on the portfolio weights. We calculate the excess returns that would have accrued in that month. At the end of each month, we update the data and repeat the calculation. At the end of 10 years, we compute the cumulative excess returns for each of the three strategies and compare them with one another and with several passive investments.

The views for the three strategies represent very different information but are generated using similar approaches. In simulations of the high-yielding currency strategy, our views are based on the assumption that the expected excess returns from holding a foreign currency are above their equilibrium value by an amount equal to the forward discount on that currency.

For example, if the equilibrium risk premium on yen, from a U.S. dollar perspective, is 1% and the forward discount (which, because of covered interest rate parity,

<!-- image -->

approximately equals the difference between the short rate on yen-denominated deposits and the short rate on dollar-denominated deposits) is 2%, then we assume the expected excess return on yen currency exposures to be 3%. We compute expected excess returns on bonds and equities by adjusting their returns away from equilibrium in a manner consistent with 100% confidence in the currency views.

In simulations of a strategy of investing in fixed income markets with high yields, we generate views by assuming that expected excess returns on bonds are above their equilibrium values by an amount equal to the difference between the bond-equivalent yield in that country and the global market-capitalizationweighted average bond-equivalent yield.

For example, if the equilibrium risk premium on bonds in a given country is 1% and the yield on the 10-year benchmark bond is 2 percentage points above the world average yield, then we assume the expected excess return for bonds in that country to be 3 %. We compute expected excess returns on currencies and equities by assuming 100% confidence in these views and adjusting returns away from equilibrium in the appropriate manner.

In simulations of a strategy of investing in equity markets with high ratios of dividend yield to bond yield, we generate views by assuming that expected excess returns on equities are above their equilibrium values by an amount equal to 50 times the difference between the ratio of dividend to bond yield in that country and the global market-capitalizationweighted average ratio of dividend to bond yield.

For example, if the equilibrium risk premium on equities in a given country is 6.0% and the dividend to bond yield ratio is 0.5 with a world average ratio of 0.4, then we assume the expected excess return for equities in that country to be 11%. We compute expected excess returns on currencies and bonds by assuming 100% confidence in these views for equities and adjusting the returns away from equilibrium in the appropriate manner.

Figures A and B show the results graphically. Figure A compares the cumulative value of $100 invested in each of the three strategies as well as in the equilibrium portfolio, which is a global market portfolio of equities and bonds, with 80% currency hedging. The strategies were structured to have risk equal to that of the equilibrium portfolio. While the graph gives a clear picture of the relative performances of the different strategies, it cannot easily convey the tradeoff between risk and return that can be obtained by taking a more or less

Figure B Historical Risk/Return Tradeoffs, July 1981 - August 1991

V 4-

<!-- image -->

LU

41

aggressive position for any given strategy.

Figure B makes such a comparison. Because the simulations have no constraints on asset weights, the risk/return tradeoffs obtained by combining the simulation portfolios with cash are linear and define the appropriate frontier for each strategy. We show each frontier, together with the risk/return positions of several benchmark portfolios-domestic bond and equity portfolios, the equilibrium portfolio and global market-capitalization-weighted bond and equity portfolios with and without currency hedging.

What we find is that strategies of investing in high-yielding currencies and in the equity markets of countries with high ratios of dividend yields to bond yields have performed remarkably well over the past 10 years. By contrast, a strategy of investing in highyielding bond markets has not added value. Although past performance is certainly no guarantee of future performance, we believe that these results, and those of similar experiments with other strategies, suggest some interesting lines of inquiry.

## Conclusion

views. By adjusting the confidence in his views, the investor can control how strongly the views influence the portfolio weights. Similarly, by specifying a ranking of confidence in different views, the investor can control which views are expressed most strongly in the portfolio. The investor can express views about the relative performance of assets as well as their absolute performance.

We hope that our series of examples-designed to illustrate the insights that quantitative modeling can provide-will stimulate investment managers to consider, or perhaps to reconsider, the application of such modeling to their own portfolios.

## Appendix

1. n assets-bonds, equities and currencies-are indexed by i = n,...,n.
2. For bonds and equities, the market capitalization is given by Mi.
6. The equilibrium-risk-premiums vector HI is given by Hl = 8K:W, where 5 is a proportionality constant based on the formulas in Black."8
7. The expected excess return, E[R], is unobservable. It is assumed to have a probability distribution that is proportional to a product of two normal distributions. The first distribution represents equilibrium; it is centered at 1I with a covariance matrix r-, where r is a constant. The second distribution represents the investor's views about k linear combinations of the elements of E(R]. These views are expressed in the following form:

<!-- formula-not-decoded -->

Here P is a known k * n matrix, Q is a k-dimensional vector, and ? is an unobservable normally distributed random vector with zero mean and a diagonal covariance matrix Q.

8. The resulting distribution for E[R is normal with a mean E[RI:

<!-- formula-not-decoded -->

3. Market weights of the n assets are given by the vector W = {W1, ... ., W,J. We define the Wis as follows:

If asset i is a bond or equity:

<!-- formula-not-decoded -->

If asset i is a currency of the jth country:

Quantitative asset allocation models have not played the important role that they should in global portfolio management. We suspect that a good part of the problem has been that users of such models have found them difficult to use and badly behaved.

We have learned that the inclusion of a global CAPM equilibrium with equities, bonds and currencies can significantly improve the behavior of these models. In particular, it allows us to distinguish between the views of the investor and the set of expected excess returns used to drive the portfolio optimization. This distinction in our approach allows us to generate optimal portfolios that start at a set of neutral weights and then tilt in

- 42 the direction of the investor's

In portfolio optimization, we use E[R] as the vector of expected excess returns.

## Footnotes

<!-- formula-not-decoded -->

where Wjc is the country weight (the sum of market weights for bonds and equities in the jth country) and A is the universal hedging constant.

4. Assets' excess returns are iven by a vector R= R1, . . .,
5. Assets excess returns are normally distributed with a covariance matrix L:.
1. For some academic discussions of this issue, see R. C Green and B. Hollifeld, "When Will Mean-Variance Efficient Portfolios Be Well Diversified?" Journal of Finance, forthcoming, and M j Best and R. R. Grauer, "On the Sensitivity of Mean-Variance Efficient Portfolios to Changes in Asset Means: Some Analytical and Computational Results," Review of Financial Studies 4 (1991), pp. 16-22.
2. H Markowitz, "Portfolio Selection," Journal of Finance, March 1952; j Lintner, "The Valuation of Risk Assets and the Selection of Risky Investments in Stock Portfolios and Capital Budgets," Review of Eco-

nomics and Statistics, February 1965; and W F Sbarpe, "Capital Asset Prices: A Theory of Market Equilibrium Under Conditions of Risk, " Journal of Finance, September 1964

3. F Black, "Universal Hedging: How to Optimize Currency Risk and Reward in International Equity Portfolios," Financial Analysts JoumaL July/August 1989.
2. 4 In actual applications of the model, we typically include more asset classes and use daily data to measure more accurately the current state of the time-varying risk structure. We intend to address issues concerning uncertainty of the covariances in another paper. For the purposes of this article, we treat the true covariances of excess returns as known.
5. We define excess return on currency-hedged assets to be total return less the short rate and excess return on currency positions to be total return less the forward premium. In Table II, all excess returns and volatilities are percentages. The currency-hedged excess return on a bond or equity at time t is given by:

<!-- formula-not-decoded -->

8. See Black, "Universal Hedging," op. cit
9. The "universal hedging" equilibrium is, of course, based on a set of simplifying assumptions, such as a world with no taxes, no capital constraints and no inflation. Exchange rates in this world are the rates of exchange between the different consumption bundles of individuals of diferent countries. While some may find the assumptions that justify universal hedging overly restrictive, this equilibrium does have the virtue of being simpler than other global CAPM equilibriums that have been described elsewhere. (See B. H. Solnik, "An Equilibrium Model of the International Capital Market," Journal of Economic Theory, August 1974, or F. L. A. Grauer, R. H Litzenberger and R. E Stehle, "Sharing Rules and Equilibrium in an International Capital Market Under Uncertainty, " Journal of Financial Economics 3 (1976), pp. 233-56) While these simplifying assumptions are necessary to justify the universal hedging equilibrium, we could easily apply the basic idea of this article-combining a global equilibrium witb investors' views-to another global equilibrium derived from a different, less restrictive, set of assumptions.

<!-- formula-not-decoded -->

10. Views can represent feelings about the relationships between observable conditions and such relative values.
11. In this article we use the term "strength" of a view to refer to its magnitude. We reserve the term "confidence" to refer to the degree of certainty with which a view is held.

where P, is the price of the asset in foreign currency, Xt the exchange rate in units offoreign currency per US dollar, R, the domestic short rate and FX, the return on a forward contract, all at time t. The return on a forward contract or, equivalently, the excess return on a foreign currency, is given by:

<!-- formula-not-decoded -->

12. We try here to develop the intuition behind our approach using some basic concepts of statistics and matrix algebra. A more formal mathematical description is given in the appendix.
13. A 'prime" symbol (e.g., P') indicates a transposed vector or matrix.

where F't+' is the one-periodforward exchange rate at time t.

- 6 We choose to normalize on 10. 7% risk here and throughout the article because it happens to be the risk of the market-capitalization-weighted 80% currency-hedged portfolio that will be held in equilibrium in our model.
7. For the purposes of this exercise, we arbitrarily assigned to each country the average historical excess return across countries, as follows-.2 for currencies, 0.4 for bonds and 5.1 for equities.
14. H Theil, Principles of Econometrics (New York: Wiley and Sons, 1971).
15. F Black and R. Litterman, "Asset Allocation: Combining Investor Views with Market Equilibrium" (Goldman, Sachs &amp; Co., September 1990).
- 16 For details of these views, see the following Goldman Sachs publications: The International Fixed Income Analyst August 2, 1991, for interest rates and The International Economics Analyst, July/August 1991, for exchange rates.
17. We discuss this situation later.
18. Black, "Universal Hedging," Op. Cit