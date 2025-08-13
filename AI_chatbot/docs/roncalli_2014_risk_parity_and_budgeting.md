## Introduction to Risk Parity and Budgeting

This book contains solutions of the tutorial exercises which are provided in Appendix B of TR-RPB:

(TR-RPB) Roncalli T. (2013), Introduction to Risk Parity and Budgeting , Chapman &amp; Hall/CRC Financial Mathematics Series, 410 pages.

<!-- image -->

Description and materials of Introduction to Risk Parity and Budgeting are available on the author's website:

http://www.thierry-roncalli.com/riskparitybook.html or on the Chapman &amp; Hall website:

http://www.crcpress.com/product/isbn/9781482207156

I am grateful to Pierre Grison, Pierre Hereil and Zhengwei Wu for their careful reading of this solution book.

## Contents

| 1   | Exercises related to modern portfolio theory        | Exercises related to modern portfolio theory                                                      |
|-----|-----------------------------------------------------|---------------------------------------------------------------------------------------------------|
|     | 1.1                                                 | Markowitz optimized portfolios . . . . . . . . . . . . . . . . . 1                                |
|     | 1.2                                                 | Variations on the efficient . 4                                                                   |
|     | 1.3                                                 | frontier . . . . . . . . . . . . . . Sharpe . . . . . . . . . . . . . . . . . 9                   |
|     | 1.4                                                 | ratio . . . . . . . . . . Beta coefficient . . . . . . . . . . . . . . . . . . . . . . . . . . 13 |
|     | 1.5                                                 | Tangency portfolio . . . . . . . . . . . . . . . . . . . . . . . . 18                             |
|     | 1.6                                                 | Information ratio . . . . . . . . . . . . . . . . . . . . . . . . 21                              |
|     | 1.7                                                 | Building a tilted portfolio . . . . . . . . . . . . . . . . . . . . 26                            |
|     | 1.8                                                 | Implied risk premium . . . . . . . . . . . . . . . . . . . . . . 30                               |
|     | 1.9                                                 | Black-Litterman model . . . . . . . . . . . . . . . . . . . . .                                   |
|     | 1.10                                                | 34 Portfolio optimization with transaction costs . . . . . . . . . 36                             |
|     | 1.11                                                | Impact of constraints on the CAPM theory . . . . . . . . . . 41                                   |
|     | 1.12                                                | Generalization of the Jagannathan-Ma shrinkage approach . 44                                      |
| 2   | Exercises related to the risk budgeting approach 51 | Exercises related to the risk budgeting approach 51                                               |
|     | 2.1                                                 | measures . . . . . . . . . . . . . . . . . . . . . . . . . . 51                                   |
|     | 2.2                                                 | Risk Weight concentration of a portfolio . . . . . . . . . . . . . . 57                           |
|     | 2.3                                                 | ERC portfolio . . . . . . . . . . . . . . . . . . . . . . . . . . 61                              |
|     | 2.4                                                 | Computing the Cornish-Fisher value-at-risk . . . . . . . .                                        |
|     | 2.5                                                 | . . 65 Risk budgeting when risk budgets are not strictly positive . 74                            |
|     | 2.6                                                 | Risk parity and factor models . . . . . . . . . . . . . . . . . 77                                |
|     | 2.7                                                 | Risk allocation with the expected shortfall risk measure . . . 82                                 |
|     | 2.8                                                 | ERC optimization problem . . . . . . . . . . . . . . . . . . . 89                                 |
|     | 2.9                                                 | Risk parity portfolios with skewness and kurtosis . . . . . . . 94                                |
| 3   | Exercises related to risk parity applications 97    | Exercises related to risk parity applications 97                                                  |
|     | 3.1                                                 | Computation of heuristic portfolios . . . . . . . . . . . . . . 97                                |
|     | 3.2                                                 | Equally weighted portfolio . . . . . . . . . . . . . . . . . . . 99                               |
|     | 3.3                                                 | Minimum variance portfolio . . . . . . . . . . . . . . . . . . 103                                |
|     | 3.4                                                 | Most diversified portfolio . . . . . . . . . . . . . . . . . . . . 111                            |
|     | 3.5                                                 | Risk allocation with yield curve factors . . . . . . . . . . . . 115                              |
|     | 3.6                                                 | Credit risk analysis of sovereign bond portfolios . . . . . . . 122                               |
|     | 3.7                                                 | Risk contributions of long-short portfolios . . . . . . . . . . . 130                             |
|     |                                                     | Risk parity funds . . . . . . . . . . . . . . . . . . . . . . . . 133                             |
|     | 3.8 3.9                                             | Frazzini-Pedersen model . . . . . . . . . . . . . . . . . . . . 137                               |
|     | 3.10                                                | Dynamic risk budgeting portfolios . . . . . . . . . . . . . . . 141                               |

## Chapter 1

## Exercises related to modern portfolio theory

## 1.1 Markowitz optimized portfolios

1. The weights of the minimum variance portfolio are: x glyph[star] 1 = 3 . 05%, x glyph[star] 2 = 3 . 05% and x glyph[star] 3 = 93 . 89%. We have σ ( x glyph[star] ) = 4 . 94%.
2. We have to solve a σ -problem (TR-RPB, page 5). The optimal value of φ is 49 . 99 and the optimized portfolio is: x glyph[star] 1 = 6 . 11%, x glyph[star] 2 = 6 . 11% and x glyph[star] 3 = 87 . 79%.
3. If the ex-ante volatility is equal to 10%, the optimal value of φ becomes 4 . 49 and the optimized portfolio is: x glyph[star] 1 = 37 . 03%, x glyph[star] 2 = 37 . 03% and x glyph[star] 3 = 25 . 94%.
4. We notice that x glyph[star] 1 = x glyph[star] 2 . This is normal because the first and second assets present the same characteristics in terms of expected return, volatility and correlation with the third asset.
5. (a) We obtain the following results:

| i MV       | σ ( x ) = 5%   | σ ( x ) = 10%   |
|------------|----------------|-----------------|
| 1 8 . 00%  | 8 . 00%        | 37 . 03%        |
| 2 0 . 64%  | 3 . 66%        | 37 . 03%        |
| 3 91 . 36% | 88 . 34%       | 25 . 94%        |
| φ + ∞      | 75 . 19        | 4 . 49          |

For the MV portfolio, we have σ ( x glyph[star] ) = 4 . 98%.

- (b) We consider the γ -formulation (TR-RPB, page 7). The corresponding dual program is (TR-RPB, page 302):

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

λ glyph[star] 1 is the Lagrange coefficient associated to the 8% minimum exposure for the first asset ( x 1 ≥ 8% in the primal program and first row of the S matrix in the dual program). max ( λ glyph[star] 2 , λ glyph[star] 3 ) is the Lagrange coefficient associated to the fully invested portfolio constraint ( ∑ 3 i =1 x i = 100% in the primal program and second and third rows of the S matrix in the dual program). Finally, the Lagrange coefficients λ glyph[star] 4 , λ glyph[star] 5 and λ glyph[star] 6 are associated to the positivity constraints of the weights x 1 , x 2 and x 3 .

- (c) We have to solve the previous quadratic programming problem by considering the value of φ corresponding to the results of Question 5(a). We obtain λ glyph[star] 1 = 0 . 0828% for the minimum variance portfolio, λ glyph[star] 1 = 0 . 0488% for the optimized portfolio with a 5% ex-ante volatility and λ glyph[star] 1 = 0 for the optimized portfolio with a 10% ex-ante volatility.
- (d) We verify that the Lagrange coefficient is zero for the optimized portfolio with a 10% ex-ante volatility, because the constraint x 1 ≥ 8% is not reached. The cost of this constraint is larger for the minimum variance portfolio. Indeed, a relaxation ε of this constraint permits to reduce the variance by a factor equal to 2 · 0 . 0828% · ε .
6. If we solve the minimum variance problem with x 1 ≥ 20%, we obtain a portfolio which has an ex-ante volatility equal to 5 . 46%. There isn't a portfolio whose volatility is smaller than this lower bound. We know that the constraints x i ≥ 0 are not reached for the minimum variance problem regardless of the constraint x 1 ≥ 20%. Let ξ be the lower bound of x 1 . Because of the previous results, we have 0% ≤ ξ ≤ 20%. We would like to find the minimum variance portfolio x glyph[star] such that the constraint x 1 ≥ ξ is reached and σ ( x glyph[star] ) = σ glyph[star] = 5%. In this case, the optimization problem with three variables reduces to a minimum variance problem with two variables with the constraint x 2 + x 3 = 1 -ξ because x glyph[star] 1 = ξ . We then have:

<!-- formula-not-decoded -->

1 We recall that µ and Σ are the vector of expected returns and the covariance matrix of asset returns.

The objective function becomes:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

The minimum variance portfolio is then:

<!-- formula-not-decoded -->

with a = ( σ 2 3 -ρ 2 , 3 σ 2 σ 3 ) /d , b = ( σ 2 2 -ρ 2 , 3 σ 2 σ 3 ) /d , c = σ 1 ( ρ 1 , 2 σ 2 -ρ 1 , 3 σ 3 ) /d and d = σ 2 2 -2 ρ 2 , 3 σ 2 σ 3 + σ 2 3 . We also have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We deduce that the optimal value ξ glyph[star] such that σ ( x glyph[star] ) = σ glyph[star] satisfies the polynomial equation of the second degree:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

By using the numerical values, the solutions of the quadratic equation are ξ 1 = 9 . 09207% and ξ 2 = -2 . 98520%. The optimal solution is then ξ glyph[star] = 9 . 09207%. In order to check this result, we report in Figure 1.1 the volatility of the minimum variance portfolio when we impose the constraint x 1 ≥ x -1 . We verify that the volatility is larger than 5% when x 1 ≥ ξ glyph[star] .

4

FIGURE 1.1 : Volatility of the minimum variance portfolio (in %)

<!-- image -->

## 1.2 Variations on the efficient frontier

1. We deduce that the covariance matrix is:

<!-- formula-not-decoded -->

We then have to solve the γ -formulation of the Markowitz problem (TRRPB, page 7). We obtain the results 2 given in Table 1.1. We represent the efficient frontier in Figure 1.2.

2. We solve the γ -problem with γ = 0. The minimum variance portfolio is then x glyph[star] 1 = 72 . 74%, x glyph[star] 2 = 49 . 46%, x glyph[star] 3 = -20 . 45% and x glyph[star] 4 = -1 . 75%. We deduce that µ ( x glyph[star] ) = 4 . 86% and σ ( x glyph[star] ) = 12 . 00%.
3. There is no solution when the target volatility σ glyph[star] is equal to 10% because the minimum variance portfolio has a volatility larger than 10%. Finding

2 The weights, expected returns and volatilities are expressed in %.

TABLE 1.1 : Solution of Question 1

| γ                   | - 1 . 00   | - 0 . 50   | - 0 . 25   | 0 . 00    | 0 . 25    | 0 . 50    | 1 . 00    | 2 . 00     |
|---------------------|------------|------------|------------|-----------|-----------|-----------|-----------|------------|
| x glyph[star] 1     | 94 . 04    | 83 . 39    | 78 . 07    | 72 . 74   | 67 . 42   | 62 . 09   | 51 . 44   | 30 . 15    |
| x glyph[star] 2     | 120 . 05   | 84 . 76    | 67 . 11    | 49 . 46   | 31 . 82   | 14 . 17   | - 21 . 13 | - 91 . 72  |
| x glyph[star] 3     | - 185 . 79 | - 103 . 12 | - 61 . 79  | - 20 . 45 | 20 . 88   | 62 . 21   | 144 . 88  | 310 . 22   |
| x glyph[star] 4     | 71 . 69    | 34 . 97    | 16 . 61    | - 1 . 75  | - 20 . 12 | - 38 . 48 | - 75 . 20 | - 148 . 65 |
| µ ( x glyph[star] ) | 1 . 34     | 3 . 10     | 3 . 98     | 4 . 86    | 5 . 74    | 6 . 62    | 8 . 38    | 11 . 90    |
| σ ( x glyph[star] ) | 22 . 27    | 15 . 23    | 12 . 88    | 12 . 00   | 12 . 88   | 15 . 23   | 22 . 27   | 39 . 39    |

FIGURE 1.2 : Markowitz efficient frontier

<!-- image -->

the optimized portfolio for σ glyph[star] = 15% or σ glyph[star] = 20% is equivalent to solving a σ -problem (TR-RPB, page 5). If σ glyph[star] = 15% (resp. σ glyph[star] = 20%), we obtain an implied value of γ equal to 0 . 48 (resp. 0 . 85). Results are given in the following Table:

| σ glyph[star]                                                                       | 15 . 00                                         | 20 . 00                                            |
|-------------------------------------------------------------------------------------|-------------------------------------------------|----------------------------------------------------|
| x glyph[star] 1 x glyph[star] 2 x glyph[star] 3 x glyph[star] 4 µ ( x glyph[star] γ | 62 . 52 15 . 58 58 . 92 - 37 . 01 6 . 55 0 . 48 | 54 . 57 - 10 . 75 120 . 58 - 64 . 41 7 . 87 0 . 85 |

4. Let x ( α ) be the portfolio defined by the relationship x ( α ) = (1 -α ) x (1) + αx (2) where x (1) is the minium variance portfolio and x (2) is the optimized portfolio with a 20% ex-ante volatility. We obtain the following results:

| α        | σ ( x ( α ) )   | µ ( x ( α ) )   |
|----------|-----------------|-----------------|
| - 0 . 50 | 14 . 42         | 3 . 36          |
| - 0 . 25 | 12 . 64         | 4 . 11          |
| 0 . 00   | 12 . 00         | 4 . 86          |
| 0 . 10   | 12 . 10         | 5 . 16          |
| 0 . 20   | 12 . 41         | 5 . 46          |
| 0 . 50   | 14 . 42         | 6 . 36          |
| 0 . 70   | 16 . 41         | 6 . 97          |
| 1 . 00   | 20 . 00         | 7 . 87          |

We have reported these portfolios in Figure 1.3. We notice that they are located on the efficient frontier. This is perfectly normal because we know that a combination of two optimal portfolios corresponds to another optimal portfolio.

FIGURE 1.3 : Mean-variance diagram of portfolios x ( α )

<!-- image -->

5. If we consider the constraint 0 ≤ x i ≤ 1, we obtain the following results:
6. (a) We have:

| σ glyph[star]       | MV      | 12 . 00      | 15 . 00   | 20 . 00   |
|---------------------|---------|--------------|-----------|-----------|
| x glyph[star] 1     | 65 . 49 | glyph[check] | 45 . 59   | 24 . 88   |
| x glyph[star] 2     | 34 . 51 | glyph[check] | 24 . 74   | 4 . 96    |
| x glyph[star] 3     | 0 . 00  | glyph[check] | 29 . 67   | 70 . 15   |
| x glyph[star] 4     | 0 . 00  | glyph[check] | 0 . 00    | 0 . 00    |
| µ ( x glyph[star] ) | 5 . 35  | glyph[check] | 6 . 14    | 7 . 15    |
| σ ( x glyph[star] ) | 12 . 56 | glyph[check] | 15 . 00   | 20 . 00   |
| γ                   | 0 . 00  | glyph[check] | 0 . 62    | 1 . 10    |

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

- (b) We solve the γ -problem and obtain the efficient frontier given in Figure 1.4.
- (c) This efficient frontier is a straight line. This line passes through the risk-free asset and is tangent to the efficient frontier of Figure 1.2. This exercise is a direct application of the Separation Theorem of Tobin.
- (d) We consider two optimized portfolios of this efficient frontier. They corresponds to γ = 0 . 25 and γ = 0 . 50. We obtain the following results:

| γ                   | 0 . 25    | 0 . 50    |
|---------------------|-----------|-----------|
| x glyph[star] 1     | 18 . 23   | 36 . 46   |
| x glyph[star] 2     | - 1 . 63  | - 3 . 26  |
| x glyph[star] 3     | 34 . 71   | 69 . 42   |
| x glyph[star] 4     | - 18 . 93 | - 37 . 86 |
| x glyph[star] 5     | 67 . 62   | 35 . 24   |
| µ ( x glyph[star] ) | 4 . 48    | 5 . 97    |
| σ ( x glyph[star] ) | 6 . 09    | 12 . 18   |

The first portfolio has an expected return equal to 4 . 48% and a volatility equal to 6 . 09%. The weight of the risk-free asset is 67 . 62%.

8

FIGURE 1.4 : Efficient frontier when the risk-free asset is introduced

<!-- image -->

This explains the low volatility of this portfolio. For the second portfolio, the weight of the risk-free asset is lower and equal to 35 . 24%. The expected return and the volatility are then equal to 5 . 97% and 12 . 18%. We note x (1) and x (2) these two portfolios. By definition, the Sharpe ratio of the market portfolio x glyph[star] is the tangency of the line. We deduce that:

<!-- formula-not-decoded -->

The Sharpe ratio of the market portfolio x glyph[star] is then equal to 0 . 2436.

- (e) By construction, every portfolio x ( α ) which belongs to the tangency line is a linear combination of two portfolios x (1) and x (2) of this efficient frontier:

<!-- formula-not-decoded -->

The market portfolio x glyph[star] is the portfolio x ( α ) which has a zero weight

in the risk-free asset. We deduce that the value α glyph[star] which corresponds to the market portfolio satisfies the following relationship:

<!-- formula-not-decoded -->

because the risk-free asset is the fifth asset of the portfolio. It follows that:

<!-- formula-not-decoded -->

We deduce that the market portfolio is:

<!-- formula-not-decoded -->

We check that the Sharpe ratio of this portfolio is 0 . 2436.

- (a) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

- (b) This problem is entirely solved in TR-RPB on page 13.

## 1.3 Sharpe ratio

1. (a) We have (TR-RPB, page 12):

<!-- formula-not-decoded -->

- (b) We have:

<!-- formula-not-decoded -->

## Introduction to Risk Parity and Budgeting

- (c) If the second asset corresponds to the risk-free asset, its volatility σ 2 and its correlation ρ with the first asset are equal to zero. We deduce that:

<!-- formula-not-decoded -->

We finally obtain that:

<!-- formula-not-decoded -->

2. (a) Let R ( x ) be the return of the portfolio x . We have:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

We deduce that the Sharpe ratio of the portfolio x is:

<!-- formula-not-decoded -->

because r = n -1 ∑ n i =1 r .

- (b) Another expression of the Sharpe ratio is:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## (d) We obtain the following results:

|     | w 1     | w 2     | w 3     | w 4     | w 5     | ∑ n i =1 w i   | SR( x | r   |
|-----|---------|---------|---------|---------|---------|----------------|-------------|
| A 1 | 38 . 5% | 38 . 5% | 57 . 7% | 19 . 2% | 57 . 7% | 211 . 7%       | 0 . 828     |
| A 2 | 25 . 5% | 25 . 5% | 34 . 1% | 17 . 0% | 85 . 1% | 187 . 3%       | 0 . 856     |

It may be surprising that the portfolio based on the set A 2 has a larger Sharpe ratio than the portfolio based on the set A 1 , because four assets of A 2 are all dominated by the assets of A 1 . Only the fifth asset of A 2 has a higher Sharpe ratio. However, we easily understand this result if we consider the previous decomposition. Indeed, this fifth asset has a higher volatility than the other assets. It follows that its contribution w 5 to the Sharpe ratio is then much greater.

## 3. (a) We have:

<!-- formula-not-decoded -->

We deduce that the Sharpe ratio is:

<!-- formula-not-decoded -->

- (b) It follows that:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

- (c) One seeks n such that:

<!-- formula-not-decoded -->

Introduction to Risk Parity and Budgeting

We deduce that:

<!-- formula-not-decoded -->

If ρ = 50% and w = 1 . 25, we obtain:

<!-- formula-not-decoded -->

Four assets are sufficient to improve the Sharpe ratio by a factor of 25%.

- (d) We notice that:

<!-- formula-not-decoded -->

If ρ = 80%, then w &lt; 1 . 12. We cannot improve the Sharpe ratio by 25% when the correlation is equal to 80%.

- (e) The most important parameter is the correlation ρ . The lower this correlation, the larger the increase of the Sharpe ratio. If the correlation is high, the gain in terms of Sharpe ratio is negligible. For instance, if ρ ≥ 80%, the gain cannot exceed 12%.
4. (a) Let R g ( x ) be the gross performance of the portfolio. We note m and p the management and performance fees. The net performance R n ( x ) is equal to:

<!-- formula-not-decoded -->

If we assume that R g ( x ) -m -Libor &gt; 0, we obtain:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

Using the numerical values, we obtain:

<!-- formula-not-decoded -->

Moreover, if we assume that the performance fees have little influence on the volatility of the portfolio 3 , the Sharpe ratio of the

3 This is not true in practice.

hedge funds portfolio is equal to:

<!-- formula-not-decoded -->

- (b) We obtain the following results:

|        | ρ      | ρ      | ρ      | ρ      | ρ      | ρ      | ρ      |
|--------|--------|--------|--------|--------|--------|--------|--------|
|        | 0 . 00 | 0 . 10 | 0 . 20 | 0 . 30 | 0 . 50 | 0 . 75 | 0 . 90 |
| n = 10 | 3 . 16 | 2 . 29 | 1 . 89 | 1 . 64 | 1 . 35 | 1 . 14 | 1 . 05 |
| n = 20 | 4 . 47 | 2 . 63 | 2 . 04 | 1 . 73 | 1 . 38 | 1 . 15 | 1 . 05 |
| n = 30 | 5 . 48 | 2 . 77 | 2 . 10 | 1 . 76 | 1 . 39 | 1 . 15 | 1 . 05 |
| n = 50 | 7 . 07 | 2 . 91 | 2 . 15 | 1 . 78 | 1 . 40 | 1 . 15 | 1 . 05 |
| + ∞    | + ∞    | 3 . 16 | 2 . 24 | 1 . 83 | 1 . 41 | 1 . 15 | 1 . 05 |

This means for instance that if the correlation among the hedge funds is equal to 20%, the Sharpe ratio of a portfolio of 30 hedge funds is multiplied by a factor of 2 . 10 with respect to the average Sharpe ratio.

- (c) If we assume that the average Sharpe ratio of single hedge funds is 0 . 5 and if we target a Sharpe ratio equal to 1 . 36 gross of fees, the multiplication factor w must satisfy the following inequality:

<!-- formula-not-decoded -->

It is then not possible to achieve a net performance of Libor + 400 bps with a volatility of 4% if the correlation between these hedge funds is larger than 20%.

## 1.4 Beta coefficient

1. (a) The beta of an asset is the ratio between its covariance with the market portfolio return and the variance of the market portfolio return (TR-RPB, page 16). In the CAPM theory, we have:

<!-- formula-not-decoded -->

where R i is the return of asset i , R ( b ) is the return of the market portfolio and r is the risk-free rate. The beta β i of asset i is:

<!-- formula-not-decoded -->

Let Σ be the covariance matrix of asset returns. We have cov ( R,R ( b )) = Σ b and var ( R ( b )) = b glyph[latticetop] Σ b . We deduce that:

<!-- formula-not-decoded -->

- (b) We recall that the mathematical operator E is bilinear. Let c be the covariance cov ( c 1 X 1 + c 2 X 2 , X 3 ). We then have:

<!-- formula-not-decoded -->

- (c) We have:

<!-- formula-not-decoded -->

with β = ( β 1 , . . . , β n ). The beta of portfolio x is then the weighted mean of asset betas. Another way to show this result is to exploit the result of Question 1(b). We have:

<!-- formula-not-decoded -->

- (d) We obtain β ( x (1) | b ) = 0 . 80 and β ( x (2) | b ) = 0 . 85.
2. The weights of the market portfolio are then b = n -1 1 .
- (a) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (c) If ρ i,j = ρ , it follows that:

glyph[negationslash]

<!-- formula-not-decoded -->

We deduce that:

(b) If ρ i,j = 0, we have:

glyph[negationslash]

with:

<!-- formula-not-decoded -->

The first derivative of f ( z ) is:

<!-- formula-not-decoded -->

If ρ ≥ 0, then f ( z ) is an increasing function for z ≥ 0 because (1 -ρ ) ≥ 0 and ρ ∑ n j =1 σ j ≥ 0. This explains why the previous result remains valid:

<!-- formula-not-decoded -->

If -( n -1) -1 ≤ ρ &lt; 0, then f ′ is decreasing if z &lt; -2 -1 ρ (1 -ρ ) -1 ∑ n j =1 σ j and increasing otherwise. We then have:

<!-- formula-not-decoded -->

In fact, the result remains valid in most cases. To obtain a counterexample, we must have large differences between the volatilities and a correlation close to -( n -1) -1 . For example, if σ 1 = 5%, σ 2 = 6%, σ 3 = 80% and ρ = -49%, we have β 1 = -0 . 100, β 2 = -0 . 115 and β 3 = 3 . 215.

- (d) We assume that σ 1 = 15%, σ 2 = 20%, σ 3 = 22%, ρ 1 , 2 = 70%, ρ 1 , 3 = 20% and ρ 2 , 3 = -50%. It follows that β 1 = 1 . 231, β 2 = 0 . 958 and β 3 = 0 . 811. We thus have found an example such that β 1 &gt; β 2 &gt; β 3 and σ 1 &lt; σ 2 &lt; σ 3 .
- (e) There is no reason that we have either ∑ n i =1 β i &lt; n or ∑ n i =1 β i &gt; n . Let us consider the previous numerical example. If b = (5% , 25% , 70%), we obtain ∑ 3 i =1 β i = 1 . 808 whereas if b = (20% , 40% , 40%), we have ∑ 3 i =1 β i = 3 . 126.

## 3. (a) We have:

<!-- formula-not-decoded -->

If β i = β j = β , then β = 1 is an obvious solution because the previous relationship is satisfied:

<!-- formula-not-decoded -->

(b) If β i = β j = β , then we have:

<!-- formula-not-decoded -->

β can only take one value, the solution is then unique. We know that the marginal volatilities are the same in the case of the minimum variance portfolio x (TR-RPB, page 173):

<!-- formula-not-decoded -->

with σ ( x ) = √ x glyph[latticetop] Σ x the volatility of the portfolio x . It follows that:

By dividing the two terms by √ x glyph[latticetop] Σ x , we obtain:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The asset betas are then the same in the minimum variance portfolio. Because we have:

<!-- formula-not-decoded -->

we deduce that:

4. (a) We have:

<!-- formula-not-decoded -->

We obtain the following system of equations:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Let us assume that the asset j has a beta greater than 1. We then have:

glyph[negationslash]

<!-- formula-not-decoded -->

glyph[negationslash]

It follows that b j ( β j -1) &gt; 0 because b j &gt; 0 (otherwise the beta is zero). We must therefore have ∑ i = j x i ( β i -1) &lt; 0. Because b i ≥ 0, it is necessary that at least one asset has a beta smaller than 1.

- (b) We use standard notations to represent Σ. We seek a portfolio such that β 1 &gt; 0, β 2 &gt; 0 and β 3 &lt; 0. To simplify this problem, we assume that the three assets have the same volatility. We also obtain the following system of inequalities:

<!-- formula-not-decoded -->

It is sufficient that b 1 ρ 1 , 3 + b 2 ρ 2 , 3 is negative and b 3 is small. For example, we may consider b 1 = 50%, b 2 = 45%, b 3 = 5%, ρ 1 , 2 = 50%, ρ 1 , 3 = 0% and ρ 2 , 3 = -50%. We obtain β 1 = 1 . 10, β 2 = 1 . 03 and β 3 = -0 . 27.

5. (a) We perform the linear regression R i,t = β i R t ( b ) + ε i,t (TR-RPB, page 16) and we obtain ˆ β i = 1 . 06.
2. (b) We deduce that the contribution c i of the market factor is (TRRPB, page 16):

<!-- formula-not-decoded -->

## 1.5 Tangency portfolio

1. To find the tangency portfolio, we can maximize the Sharpe ratio or determine the efficient frontier by including the risk-free asset in the asset universe (see Exercise 1.2 on page 4). We obtain the following result:

| r           | 2%               | 3%               | 4%               |
|-------------|------------------|------------------|------------------|
| x 1         | 10 . 72%         | 13 . 25%         | 17 . 43%         |
| x 2         | 12 . 06%         | 12 . 34%         | 12 . 80%         |
| x 3         | 28 . 92%         | 29 . 23%         | 29 . 73%         |
| x 4 µ ( x ) | 48 . 30% 8 . 03% | 45 . 19% 8 . 27% | 40 . 04% 8 . 68% |
| σ ( x )     | 4 . 26%          | 4 .              | 4 . 84%          |
|             | . 29%            | 45%              |                  |
| SR( x | r ) | 141              | 118 . 30%        | 96 . 65%         |

- (a) The tangency portfolio is x = (10 . 72% , 12 . 06% , 28 . 92% , 48 . 30%) if the return of the risk-free asset is equal to 2%. Its Sharpe ratio is 1 . 41.
- (b) The tangency portfolio becomes:

<!-- formula-not-decoded -->

and SR( x | r ) is equal to 1 . 18.

- (c) The tangency portfolio becomes

<!-- formula-not-decoded -->

and SR( x | r ) is equal to 0 . 97.

- (d) When r rises, the weight of the first asset increases whereas the weight of the fourth asset decreases. This is because the tangency portfolio must have a higher expected return, that is a higher volatility when r increases. The tangency portfolio will then be more exposed to high volatility assets (typically, the first asset) and less exposed to low volatility assets (typically, the fourth asset).
2. We recall that the optimization problem is (TR-RPB, page 19):

<!-- formula-not-decoded -->

We write it as a QP program:

<!-- formula-not-decoded -->

with γ = φ -1 . With the long-only constraint, we obtain the results given in Table 1.2.

- (a) The portfolio which minimizes the tracking error volatility is the benchmark. The portfolio which maximizes the tracking error volatility is the solution of the optimization problem:

<!-- formula-not-decoded -->

We obtain x = (0% , 0% , 0% , 100%).

- (b) There are an infinite number of solutions. In Figure 1.5, we report the relationship between the excess performance µ ( x | b ) and the tracking error volatility σ ( x | b ). We notice that the first part of this relationship is a straight line. In the second panel, we verify that

TABLE 1.2 : Solution of Question 2

|             | b        | min σ ( e )   | max σ ( e )   | σ ( e ) = 3%   | maxIR( x   | | b )   |
|-------------|----------|---------------|---------------|----------------|------------|---------|
| x 1         | 60 . 00% | 60 . 00%      | 0 . 00%       | 83 . 01%       | 60 . 33%   |         |
| x 2         | 30 . 00% | 30 . 00%      | 0 . 00%       | 16 . 99%       | 29 . 92%   |         |
| x 3         | 10 . 00% | 10 . 00%      | 0 . 00%       | 0 . 00%        | 9 . 75%    |         |
| x 4         | 0 . 00%  | 0 . 00%       | 100 . 00%     | 0 . 00%        | 0 . 00%    |         |
| µ ( x )     | 12 . 80% | 12 . 80%      | 6 . 00%       | 14 . 15%       | 12 . 82%   |         |
| σ ( x )     | 10 . 99% | 10 . 99%      | 5 . 00%       | 13 . 38%       | 11 . 03%   |         |
| SR( x | 3%) | 89 . 15% | 89 . 15%      | 60 . 00%      | 83 . 32%       | 89 . 04%   |         |
| µ ( x | b ) | 0 . 00%  | 0 . 00%       | - 6 . 80%     | 1 . 35%        | 0 . 02%    |         |
| σ ( x | b ) | 0 . 00%  | 0 . 00%       | 12 . 08%      | 3 . 00%        | 0 . 05%    |         |
| IR( x | b ) | 0 . 00%  | 0 . 00%       | - 56 . 31%    | 45 . 01%       | 46 . 54%   |         |

FIGURE 1.5 : Maximizing the information ratio

<!-- image -->

the information ratio is constant and is equal to 46 . 5419%. In fact, the solutions which maximize the information ratio correspond to optimized portfolios such that the weight of the third asset remains positive (third panel). This implies that σ ( x | b ) ≤ 1 . 8384%. For instance, one possible solution is x = (60 . 33% , 29 . 92% , 9 . 75% , 0 . 00%). Another solution is x = (66 . 47% , 28 . 46% , 5 . 06% , 0 . 00%).

- (c) With the constraint x i ∈ [10% , 50%], the portfolio with the lowest tracking error volatility is x = (50% , 30% , 10% , 10%). Its information ratio is negative and is equal to -0 . 57. This means that the portfolio has a negative excess return. The portfolio with the highest tracking error volatility is x = (10% , 10% , 30% , 50%) and σ ( e ) is equal to 8 . 84%. In fact, there is no portfolio which satisfies the constraint x i ∈ [10% , 50%] and has a positive information ratio.
- (d) When r = 3%, the tangency portfolio is:

<!-- formula-not-decoded -->

and has an information ratio equal to -0 . 55. This implies that there is no equivalence between the Sharpe ratio ordering and the information ratio ordering.

## 1.6 Information ratio

1. (a) We have R ( b ) = b glyph[latticetop] R and R ( x ) = x glyph[latticetop] R . The tracking error is then:

<!-- formula-not-decoded -->

It follows that the volatility of the tracking error is:

<!-- formula-not-decoded -->

- (b) The definition of ρ ( x, b ) is:

<!-- formula-not-decoded -->

We obtain:

<!-- formula-not-decoded -->

- (c) We have:

<!-- formula-not-decoded -->

We deduce that the correlation between portfolio x and benchmark b is:

<!-- formula-not-decoded -->

- (d) Using Equation (1.1), we deduce that:

<!-- formula-not-decoded -->

because ρ ( x, b ) ≥ -1. We then have:

<!-- formula-not-decoded -->

Using Equation (1.2), we obtain:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

- (e) The lower bound is | σ ( x ) -σ ( b ) | . Even if the correlation is close to one, the volatility of the tracking error may be high because portfolio x and benchmark b don't have the same level of volatility. This happens when the portfolio is leveraged with respect to the benchmark.
2. (a) If σ ( x | b ) = σ ( y | b ), then:

<!-- formula-not-decoded -->

The two portfolios have the same tracking error volatility, but one portfolio has a greater excess return. In this case, it is obvious that x is preferred to y .

glyph[negationslash]

- (b) If σ ( x | b ) = σ ( y | b ) and IR( x | b ) ≥ IR( y | b ), we consider a combination of benchmark b and portfolio x :

<!-- formula-not-decoded -->

with α ≥ 0. It follows that:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

We finally obtain that:

<!-- formula-not-decoded -->

Every combination of benchmark b and portfolio x has then the same information ratio than portfolio x . In particular, we can take:

<!-- formula-not-decoded -->

In this case, portfolio z has the same tracking error volatility than portfolio y :

<!-- formula-not-decoded -->

but a higher excess return:

<!-- formula-not-decoded -->

So, we prefer portfolio x to portfolio y .

- (c) We have:

<!-- formula-not-decoded -->

Portfolio z which is defined by:

<!-- formula-not-decoded -->

has then the same tracking error volatility than portfolio y , but a higher excess return:

<!-- formula-not-decoded -->

In Figure 1.6, we have represented portfolios x , y and z . We verify that z glyph[follows] y implying that x glyph[follows] y .

FIGURE 1.6 : Information ratio of portfolio z

<!-- image -->

3. (a) Let z ( x 0 ) be the combination of the tracker x 0 and the portfolio x . We have:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (b) We have to find α such that σ ( z ( x 0 ) | b ) = σ ( y | b ). The equation is:

<!-- formula-not-decoded -->

It is a second-order polynomial equation:

<!-- formula-not-decoded -->

with A = σ 2 ( x | x 0 ), B = σ 2 ( x | b ) -σ 2 ( x | x 0 ) -σ 2 ( x 0 | b ) and C = σ 2 ( x 0 | b ) -σ 2 ( y | b ). Using the numerical values, we obtain α = 42 . 4%. We deduce that µ ( z ( x 0 ) | b ) = 97 bps and IR( z ( x 0 ) | b ) = 0 . 32.

- (c) In Figure 1.7, we have represented portfolios x 0 , x , y , z and z ( x 0 ). In this case, we have y glyph[follows] z ( x 0 ). We conclude that the preference ordering based on the information ratio is not valid when it is difficult to replicate the benchmark b .

FIGURE 1.7 : Information ratio of portfolio z ( x 0 )

<!-- image -->

## 1.7 Building a tilted portfolio

1. The ERC portfolio is defined in TR-RPB page 119. We obtain the following results:
2. The benchmark b is the ERC portfolio. Using the tracking-error optimization problem (TR-RPB, page 19), we obtain the optimized portfolios given in Table 1.3.
3. (a) If the tracking error volatility is set to 1%, the optimal portfolio is (38 . 50% , 20 . 16% , 20 . 18% , 21 . 16%). The excess return is equal to 1 . 13%, which implies an information ratio equal to 1 . 13.
4. (b) If the tracking error is equal to 10%, the information ratio of the optimal portfolio decreases to 0 . 81.

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 32 . 47% | 10 . 83% | 3 . 52% | 25 . 00%           |
|       2 | 25 . 41% | 13 . 84% | 3 . 52% | 25 . 00%           |
|       3 | 21 . 09% | 16 . 67% | 3 . 52% | 25 . 00%           |
|       4 | 21 . 04% | 16 . 71% | 3 . 52% | 25 . 00%           |

TABLE 1.3 : Solution of Question 2

| σ ( e )     | 0%       | 1%       | 5%       | 10%      | max       |
|-------------|----------|----------|----------|----------|-----------|
| x 1         | 32 . 47% | 38 . 50% | 63 . 48% | 96 . 26% | 0 . 00%   |
| x 2         | 25 . 41% | 20 . 16% | 0 . 00%  | 0 . 00%  | 0 . 00%   |
| x 3         | 21 . 09% | 20 . 18% | 15 . 15% | 0 . 00%  | 0 . 00%   |
| x 4         | 21 . 04% | 21 . 16% | 21 . 37% | 3 . 74%  | 100 . 00% |
| µ ( x | b ) |          | 1 . 13%  | 5 . 66%  | 8 . 05%  | 3 . 24%   |
| σ ( x | b ) |          | 1 . 00%  | 5 . 00%  | 10 . 00% | 25 . 05%  |
| IR( x | b ) |          | 1 . 13   | 1 . 13   | 0 . 81   | 0 . 13    |
| σ ( x )     | 14 . 06% | 13 . 89% | 13 . 86% | 14 . 59% | 30 . 00%  |
| ρ ( x | b ) |          | 99 . 75% | 93 . 60% | 75 . 70% | 55 . 71%  |

## (c) We have 4 :

<!-- formula-not-decoded -->

We suppose that ρ ( x | b ) ∈ [ ρ min , ρ max ]. Because x may be equal to b , ρ max is equal to 1. We deduce that:

<!-- formula-not-decoded -->

If ρ min = -1, the upper bound of the tracking error volatility is:

<!-- formula-not-decoded -->

If ρ min = 0, the upper bound becomes:

<!-- formula-not-decoded -->

If ρ min = 50%, we use the Cauchy-Schwarz inequality and we obtain:

<!-- formula-not-decoded -->

Because we have imposed a long-only constraint, it is difficult to find a portfolio which has a negative correlation. For instance, if we consider the previous results, we observe that the correlation

4 We recall that the correlation between portfolio x and benchmark b is equal to:

<!-- formula-not-decoded -->

TABLE 1.4 : Solution of Question 3

| σ ( e )     | 0%       | 1%       | 5%        | 10%        | 35%         |
|-------------|----------|----------|-----------|------------|-------------|
| x 1         | 32 . 47% | 38 . 50% | 62 . 65%  | 92 . 82%   | 243 . 72%   |
| x 2         | 25 . 41% | 20 . 16% | - 0 . 83% | - 27 . 07% | - 158 . 28% |
| x 3         | 21 . 09% | 20 . 18% | 16 . 54%  | 11 . 99%   | - 10 . 77%  |
| x 4         | 21 . 04% | 21 . 16% | 21 . 65%  | 22 . 27%   | 25 . 34%    |
| µ ( x | b ) |          | 1 . 13%  | 5 . 67%   | 11 . 34%   | 39 . 71%    |
| σ ( x | b ) |          | 1 . 00%  | 5 . 00%   | 10 . 00%   | 35 . 00%    |
| IR( x | b ) |          | 1 . 13   | 1 . 13    | 1 . 13     | 1 . 13      |
| σ ( x )     | 14 . 06% | 13 . 89% | 13 . 93%  | 15 . 50%   | 34 . 96%    |
| ρ ( x | b ) |          | 99 . 75% | 93 . 62%  | 77 . 55%   | 19 . 81%    |

is larger than 50%. In this case, σ ( x ) glyph[similarequal] σ ( b ) and the order of magnitude of σ ( x | b ) is σ ( b ). Because σ ( b ) is equal to 14 . 06%, it is not possible to find a portfolio which has a tracking error volatility equal to 35%. Even if we consider that ρ ( x | b ) = 0, the order of magnitude of σ ( x | b ) is √ 2 σ ( b ), that is 28%. We are far from the target value which is equal to 35%. In fact, the portfolio which maximizes the tracking error volatility is (0% , 0% , 0% , 100%) and the maximum tracking error volatility is 25 . 05%. We conclude that there is no solution to this question.

3. We obtain the results given in Table 1.4. The deletion of the long-only constraint permits now to find a portfolio with a tracking error volatility which is equal to 35%. We notice that optimal portfolios have the same information ratio. This is perfectly normal because the efficient frontier { σ ( x glyph[star] | b ) , µ ( x glyph[star] | b ) } is a straight line when there is no constraint 5 (TRRPB, page 21). It follows that:

<!-- formula-not-decoded -->

Let x 0 be one optimized portfolio corresponding to a given tracking error volatility. Without any constraints, the optimized portfolios may be written as:

<!-- formula-not-decoded -->

We then decompose the optimized portfolio x glyph[star] as the sum of the benchmark b and a leveraged long-short portfolio x 0 -b . Let us consider the previous results with x 0 corresponding to the optimal portfolio for a 1% tracking error volatility. We verify that the optimal portfolio which has a tracking error volatility equal to 5% (resp. 10% and 35%) is a portfolio

5 For instance, we have reported the constrained and unconstrained efficient frontiers in Figure 1.8.

## Exercises related to modern portfolio theory 29

FIGURE 1.8 : Constrained and unconstrained efficient frontier

<!-- image -->

leveraged 5 times (resp. 10 and 35 times) with respect to x 0 . Indeed, we have:

<!-- formula-not-decoded -->

We deduce that the leverage is the ratio of tracking error volatilities:

<!-- formula-not-decoded -->

In this case, we verify that:

<!-- formula-not-decoded -->

## 1.8 Implied risk premium

1. (a) The optimal portfolio is the solution of the following optimization problem:

<!-- formula-not-decoded -->

The first-order condition ∂ x U ( x ) = 0 is:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

We verify that the optimal portfolio is a linear function of the risk premium π = µ -r 1 .

- (b) If the investor holds the portfolio x 0 , he thinks that it is an optimal investment. We then have:

<!-- formula-not-decoded -->

We deduce that the implied risk premium is:

<!-- formula-not-decoded -->

The risk premium is related to three parameters which depend on the investor (the risk aversion φ and the composition of the portfolio x 0 ) and a market parameter (the covariance matrix Σ).

- (c) Because π = φ Σ x 0 , we have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (d) It follows that:

We know that:

We deduce that:

<!-- formula-not-decoded -->

The implied risk premium of asset i is then a linear function of its marginal volatility and the proportionality factor is the Sharpe ratio of the portfolio.

- (e) In microeconomics, the price of a good is equal to its marginal cost at the equilibrium. We retrieve this marginalism principle in the relationship between the asset price π i and the asset risk, which is equal to the product of the Sharpe ratio and the marginal volatility of the asset.
- (f) We have:

<!-- formula-not-decoded -->

Another expression of the Sharpe ratio is then:

<!-- formula-not-decoded -->

It is the ratio of the sum of implied risk premia divided by the sum of marginal volatilities. We also notice that:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

In this case, the Sharpe ratio is the weighted sum of implied risk premia divided by the sum of risk contributions. In fact, it is the definition of the Sharpe ratio:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

2. (a) Let x glyph[star] be the market portfolio. The implied risk premium is:

<!-- formula-not-decoded -->

The vector of asset betas is:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

or:

<!-- formula-not-decoded -->

For asset i , we obtain:

<!-- formula-not-decoded -->

or equivalently:

<!-- formula-not-decoded -->

We retrieve the CAPM relationship.

- (b) The beta is generally defined in terms of risk:

<!-- formula-not-decoded -->

We sometimes forget that it is also equal to:

<!-- formula-not-decoded -->

It is the ratio between the risk premium of the asset and the excess return of the market portfolio.

3. (a) As the volatility of the portfolio σ ( x ) is a convex risk measure, we have (TR-RPB, page 78):

<!-- formula-not-decoded -->

We deduce that MR i ≤ σ i . Moreover, we have MR i ≥ 0 because ρ i,j ≥ 0. The marginal volatility is then bounded:

<!-- formula-not-decoded -->

Using the fact that π i = SR( x | r ) · MR i , we deduce that:

<!-- formula-not-decoded -->

- (b) π i is equal to the upper bound when MR i = σ i , that is when the portfolio is fully invested in the i th asset:

glyph[negationslash]

<!-- formula-not-decoded -->

- (c) We have (TR-RPB, page 101):

glyph[negationslash]

<!-- formula-not-decoded -->

If ρ i,j = 0 and x i = 0, then MR i = 0 and π i = 0. The risk premium of the asset reaches then the lower bound when this asset is not correlated to the other assets and when it is not invested.

- (d) Negative correlations do not change the upper bound, but the lower bound may be negative because the marginal volatility may be negative.
4. (a) Results are given in the following table:
- (b) Results are given in the following table:
- (c) Results are given in the following table:
- (d) If we compare the results of the second portfolio with respect to the results of the first portfolio, we notice that the risk premium of the third asset increases whereas the risk premium of the first and second assets decreases. The second investor is then overweighted in the third asset, because he implicitly considers that the third asset is very well rewarded. If we consider the results of the third portfolio, we verify that the risk premium may be strictly positive even if the weight of the asset is equal to zero.

| i       | x i      | MR i     | π i      | β i    | π i /π ( x )   |
|---------|----------|----------|----------|--------|----------------|
| 1       | 25 . 00% | 20 . 08% | 10 . 04% | 1 . 52 | 1 . 52         |
| 2       | 25 . 00% | 12 . 28% | 6 . 14%  | 0 . 93 | 0 . 93         |
| 3       | 50 . 00% | 10 . 28% | 5 . 14%  | 0 . 78 | 0 . 78         |
| π ( x ) |          |          | 6 . 61%  |        |                |

| i       | x i      | MR i     | π i     | β i    | π i /π ( x )   |
|---------|----------|----------|---------|--------|----------------|
| 1       | 5 . 00%  | 9 . 19%  | 4 . 59% | 0 . 66 | 0 . 66         |
| 2       | 5 . 00%  | 2 . 33%  | 1 . 17% | 0 . 17 | 0 . 17         |
| 3       | 90 . 00% | 14 . 86% | 7 . 43% | 1 . 07 | 1 . 07         |
| π ( x ) |          |          | 6 . 97% |        |                |

| i       | x i       | MR i     | π i      | β i    | π i /π ( x )   |
|---------|-----------|----------|----------|--------|----------------|
| 1       | 100 . 00% | 25 . 00% | 12 . 50% | 1 . 00 | 1 . 00         |
| 2       | 0 . 00%   | 10 . 00% | 5 . 00%  | 0 . 40 | 0 . 40         |
| 3       | 0 . 00%   | 3 . 75%  | 1 . 88%  | 0 . 15 | 0 . 15         |
| π ( x ) |           |          | 12 . 50% |        |                |

## 1.9 Black-Litterman model

1. (a) We consider the portfolio optimization problem in the presence of a benchmark (TR-RPB, page 17). We obtain the following results (expressed in %):
2. (a) Let b be the benchmark (that is the equally weighted portfolio). We recall that the implied risk aversion parameter is:

| σ ( x glyph[star]   | 1 . 00   | 2 . 00   | 3 . 00   | 4 . 00   | 5 . 00   |
|---------------------|----------|----------|----------|----------|----------|
| x glyph[star] 1     | 35 . 15  | 36 . 97  | 38 . 78  | 40 . 60  | 42 . 42  |
| x glyph[star] 2     | 26 . 32  | 19 . 30  | 12 . 28  | 5 . 26   | - 1 . 76 |
| x glyph[star] 3     | 38 . 53  | 43 . 74  | 48 . 94  | 54 . 14  | 59 . 34  |
| µ ( x glyph[star]   | 1 . 31   | 2 . 63   | 3 . 94   | 5 . 25   | 6 . 56   |

<!-- formula-not-decoded -->

and the implied risk premium is:

<!-- formula-not-decoded -->

We obtain φ = 3 . 4367, ˜ µ 1 = 7 . 56%, ˜ µ 2 = 8 . 94% and ˜ µ 3 = 5 . 33%.

- (b) In this case, the views of the portfolio manager corresponds to the trends observed in the market. We then have P = I n , Q = ˆ µ and 6 Ω = diag ( σ 2 (ˆ µ 1 ) , . . . , σ 2 (ˆ µ n ) ) . The views Pµ = Q + ε become:

<!-- formula-not-decoded -->

with ε ∼ N ( 0 , Ω).

- (c) We have (TR-RPB, page 25):

<!-- formula-not-decoded -->

We obtain ¯ µ 1 = 5 . 16%, ¯ µ 2 = 2 . 38% and ¯ µ 3 = 2 . 47%.

- (d) We optimize the quadratic utility function with φ = 3 . 4367. The Black-Litterman portfolio is then x 1 = 56 . 81%, x 2 = -23 . 61% and x 3 = 66 . 80%. Its volatility tracking error is σ ( x | b ) = 8 . 02% and its alpha is µ ( x | b ) = 10 . 21%.

6 If we suppose that the trends are not correlated.

FIGURE 1.9 : Efficient frontier of TE and BL portfolios

<!-- image -->

3. (a) If τ = 0, ¯ µ = ˜ µ . The BL portfolio x is then equal to the neutral portfolio b . We also have:

<!-- formula-not-decoded -->

In this case, ¯ µ is independent from the implied risk premium ˆ µ and is exactly equal to the estimated trends ˆ µ . The BL portfolio x is then the Markowitz optimized portfolio with the given value of φ .

- (b) We would like to find the BL portfolio such that σ ( x | b ) = 3%. We know that σ ( x | b ) = 0 if τ = 0. Thanks to Question 2(d), we also know that σ ( x | b ) = 8 . 02% if τ = 1%. It implies that the optimal portfolio corresponds to a specific value of τ which is between 0 and 1%. If we apply the bi-section algorithm, we find that τ glyph[star] = 0 . 242%. The composition of the optimal portfolio is then x glyph[star] 1 = 41 . 18%, x glyph[star] 2 = 11 . 96% and x glyph[star] 3 = 46 . 85%. We obtain an alpha equal to 3 . 88%, which is a little bit smaller than the alpha of 3 . 94% obtained for the TE portfolio.
- (c) We have reported the relationship between σ ( x | b ) and µ ( x | b ) in Figure 1.9. We notice that the information ratio of BL portfolios is

very close to the information ratio of TE portfolios. We may explain that because of the homogeneity of the estimated trends ˆ µ i and the volatilities σ (ˆ µ i ). If we suppose that σ (ˆ µ 1 ) = 1%, σ (ˆ µ 2 ) = 5% and σ (ˆ µ 3 ) = 15%, we obtain the relationship #2. In this case, the BL model produces a smaller information ratio than the TE model. We explain this because ¯ µ is the right measure of expected return for the BL model whereas it is ˆ µ for the TE model. We deduce that the ratios ¯ µ i / ˆ µ i are more volatile for the parameter set #2, in particular when τ is small.

## 1.10 Portfolio optimization with transaction costs

1. (a) The turnover is defined in TR-RPB on page 58. Results are given in Table 1.5.
2. (b) The relationship is reported in Figure 1.10. We notice that the turnover is not an increasing function of the tracking error volatility. Controlling the last one does not then permit to control the turnover.
3. (c) We consider the optimization program given in TR-RPB on page 59. Results are reported in Figure 1.11. We note that the turnover constraint reduces the risk/return tradeoff of MVO portfolios.
4. (d) We obtain the results reported in Table 1.6. We notice that there is no solution if τ + = 10%. if τ + = 80%, we retrieve the unconstrained optimized portfolio.
5. (e) Results are reported in Figure 1.12. After having rebalanced the allocation seven times, we obtain a portfolio which is located on the efficient frontier.

TABLE 1.5 : Solution of Question 1(a)

| σ glyph[star]       | EW      | 4 . 00   | 4 . 50   | 5 . 00   | 5 . 50   | 6 . 00   |
|---------------------|---------|----------|----------|----------|----------|----------|
| x glyph[star] 1     | 16 . 67 | 28 . 00  | 14 . 44  | 4 . 60   | 0 . 00   | 0 . 00   |
| x glyph[star] 2     | 16 . 67 | 41 . 44  | 40 . 11  | 39 . 14  | 34 . 34  | 26 . 18  |
| x glyph[star] 3     | 16 . 67 | 11 . 99  | 14 . 86  | 16 . 94  | 17 . 99  | 18 . 13  |
| x glyph[star] 4     | 16 . 67 | 17 . 24  | 24 . 89  | 30 . 44  | 35 . 38  | 39 . 79  |
| x glyph[star] 5     | 16 . 67 | 0 . 00   | 0 . 00   | 0 . 00   | 0 . 00   | 0 . 00   |
| x glyph[star] 6     | 16 . 67 | 1 . 33   | 5 . 70   | 8 . 88   | 12 . 29  | 15 . 91  |
| µ ( x glyph[star] ) | 6 . 33  | 6 . 26   | 6 . 84   | 7 . 26   | 7 . 62   | 7 . 93   |
| σ ( x glyph[star] ) | 5 . 63  | 4 . 00   | 4 . 50   | 5 . 00   | 5 . 50   | 6 . 00   |
| τ ( x | x (0) )     | 0 . 00  | 73 . 36  | 63 . 32  | 73 . 04  | 75 . 42  | 68 . 17  |

FIGURE 1.10 : Relationship between tracking error volatility and turnover

<!-- image -->

FIGURE 1.11 : Efficient frontier with turnover constraints

<!-- image -->

TABLE 1.6 : Solution of Question 1(d)

| τ +                 | EW      | 10 . 00   | 20 . 00   | 40 . 00   | 80 . 00   |
|---------------------|---------|-----------|-----------|-----------|-----------|
| x glyph[star] 1     | 16 . 67 |           | 16 . 67   | 16 . 67   | 4 . 60    |
| x glyph[star] 2     | 16 . 67 |           | 26 . 67   | 34 . 82   | 39 . 14   |
| x glyph[star] 3     | 16 . 67 |           | 16 . 67   | 16 . 67   | 16 . 94   |
| x glyph[star] 4     | 16 . 67 |           | 16 . 67   | 18 . 51   | 30 . 44   |
| x glyph[star] 5     | 16 . 67 |           | 11 . 15   | 0 . 26    | 0 . 00    |
| x glyph[star] 6     | 16 . 67 |           | 12 . 18   | 13 . 07   | 8 . 88    |
| µ ( x glyph[star] ) | 6 . 33  |           | 6 . 39    | 7 . 14    | 7 . 26    |
| σ ( x glyph[star] ) | 5 . 63  |           | 5 . 00    | 5 . 00    | 5 . 00    |
| τ ( x | x (0) )     | 0 . 00  |           | 20 . 00   | 40 . 00   | 73 . 04   |

FIGURE 1.12 : Path of rebalanced portfolios

<!-- image -->

2. (a) The weight x i of asset i is equal to the actual weight x (0) i plus the positive change x + i minus the negative change x -i :

<!-- formula-not-decoded -->

The transactions costs are equal to:

<!-- formula-not-decoded -->

Their financing are done by considering a part of the actual wealth:

<!-- formula-not-decoded -->

Moreover, the expected return of the portfolio is equal to µ ( x ) -C . We deduce that the γ -problem of Markowitz becomes:

<!-- formula-not-decoded -->

The associated QP problem is:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

- (b) We obtain the following results:

|                                         | EW             | #1            | #2             |
|-----------------------------------------|----------------|---------------|----------------|
| x glyph[star] 1                         | 16 . 67        | 4 . 60        | 16 . 67        |
| x glyph[star] 2                         | 16 . 67        | 39 . 14       | 30 . 81        |
| x glyph[star] 3                         | 16 . 67        | 16 . 94       | 16 . 67        |
| x glyph[star] 4                         | 16 . 67        | 30 . 44       | 22 . 77        |
| x glyph[star] 5                         | 16 . 67        | 0 . 00        | 0 . 00         |
| x glyph[star] 6                         | 16 . 67 6 . 33 | 8 . 88 7 . 26 | 12 . 46 7 . 17 |
| µ ( x glyph[star] ) σ ( x glyph[star] ) | 5 . 63         | 5 . 00        | 5 . 00         |
| C                                       |                | 1 . 10        | 0 . 62         |
| µ ( x glyph[star] ) -C                  |                | 6 . 17        | 6 . 55         |

The portfolio #1 is optimized without taking into account the transaction costs. We obtain an expected return equal to 7 . 26%. However, the trading costs C are equal to 1 . 10% and reduce the net expected return to 6 . 17%. By taking into account the transaction costs, it is possible to find an optimized portfolio #2 which has a net expected return equal to 6 . 55%.

- (c) In the case of a long-only portfolio, the financing of transaction costs is done by the long positions:

<!-- formula-not-decoded -->

In a long-short portfolio, the cost C may be financed by both the long and short positions. We then have to choose how to finance it. For instance, if we suppose that 50% (resp. 50%) of the cost is financed by the short (resp. long) positions, we obtain:

<!-- formula-not-decoded -->

with 1 i an indicator function which takes the value 1 if we want to be long in the asset i or 0 if we want to be short. x S and x L indicate the maximum short and long exposures by asset. As previously, it is then easy to write the corresponding QP program.

## 1.11 Impact of constraints on the CAPM theory

1. (a) At the equilibrium, we have:

<!-- formula-not-decoded -->

We introduce the notation β ( e i | x ) to design the beta of asset i with respect to portfolio x . The previous relationship can be written as follows:

<!-- formula-not-decoded -->

- (b) We have:

<!-- formula-not-decoded -->

We recall that:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

The risk premium of asset i can be decomposed as the sum of the beta return π ( e i | x ) and the deviation δ i ( x glyph[star] , x ), which depends on the marginal volatilities and the Sharpe ratios.

- (c) The beta return overestimates the risk premium of asset i if π ( e i | x ) &gt; µ i -r , that is when δ i ( x glyph[star] , x ) &lt; 0. We then have:

<!-- formula-not-decoded -->

or:

<!-- formula-not-decoded -->

Because SR( x glyph[star] | r ) &gt; SR( x | r ), it follows that MR i ( x ) glyph[greatermuch] MR i ( x glyph[star] ). We conclude that the beta return overestimates the risk premium of asset i if its marginal volatility MR i ( x ) in the portfolio x is large enough compared to its marginal volatility MR i ( x glyph[star] ) in the market portfolio x glyph[star] .

(d) We have:

<!-- formula-not-decoded -->

because 1 glyph[latticetop] x = 1. The optimization program is then:

<!-- formula-not-decoded -->

We deduce that the first-order condition is:

<!-- formula-not-decoded -->

or:

<!-- formula-not-decoded -->

We have:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

The return variance of x glyph[star] is also:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

x glyph[star] satisfies then the first-order condition.

- (e) The first-order condition is ( µ -r 1 ) -φ Σ x = 0 . The solution is then:

<!-- formula-not-decoded -->

The value of the utility function at the optimum is:

<!-- formula-not-decoded -->

We also have:

<!-- formula-not-decoded -->

We obtain:

<!-- formula-not-decoded -->

Maximizing the utility function is then equivalent to maximizing the Sharpe ratio. In fact, the tangency portfolio corresponds to the value of φ such that 1 glyph[latticetop] x glyph[star] = 1 (no cash in the portfolio). We have:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

We deduce that the tangency portfolio is equal to:

<!-- formula-not-decoded -->

## 2. (a) We obtain the following results:

| i            | x glyph[star] i   | β ( e i | x glyph[star] ) MR i (   | x glyph[star] ) π ( e i | x glyph[star] )   |
|--------------|-------------------|------------------------------------|---------------------------------------------|
| 1 - 13 . 27% | 1 . 77%           | 6 . 46%                            | 5 . 00%                                     |
| 2 21 . 27%   | 1 . 77%           | 6 . 46%                            | 5 . 00%                                     |
| 3 62 . 84%   | 0 . 71%           | 2 . 58%                            | 2 . 00%                                     |
| 4 29 . 16%   | 1 . 42%           | 5 . 17%                            | 4 . 00%                                     |

We verify that π ( e i | x ) = µ i -r .

- (b) We obtain the following results:

|   i | β ( e i | x )   | MR i ( x )   | π ( e i |   | x ) δ i ( x glyph[star] ,x )   |
|-----|-----------------|--------------|-------------|--------------------------------|
|   1 | 2 . 96%         | 11 . 79%     | 8 . 38%     | - 3 . 38%                      |
|   2 | 1 . 77%         | 7 . 04%      | 5 . 00%     | 0 . 00%                        |
|   3 | 0 . 71%         | 2 . 82%      | 2 . 00%     | 0 . 00%                        |
|   4 | 1 . 42%         | 5 . 63%      | 4 . 00%     | 0 . 00%                        |

Even if x is a tangency portfolio, the beta return differs from the risk premium because of the constraints. By imposing that x i ≥ 0, we overestimate the beta of the first asset and its beta return. This explains that δ 1 ( x glyph[star] , x ) &lt; 0.

- (c) We obtain the following results:
- (d) We consider the portfolio x = (0% , 0% , 50% , 50%). We obtain the following results:

|   i | x i      | β ( e i |   | MR i ( x )   | π ( e i | x )   | δ i ( x glyph[star] ,x )   |
|-----|----------|-------------|--------------|-----------------|----------------------------|
|   1 | 10 . 00% | 3 . 04      | 16 . 26%     | 9 . 82%         | - 4 . 82%                  |
|   2 | 10 . 00% | 1 . 83      | 9 . 79%      | 5 . 91%         | - 0 . 91%                  |
|   3 | 48 . 55% | 0 . 40      | 2 . 13%      | 1 . 28%         | 0 . 72%                    |
|   4 | 31 . 45% | 1 . 02      | 5 . 44%      | 3 . 28%         | 0 . 72%                    |

|   i | x i      | β ( e i |   | MR i ( x )   | π ( e i | x )   | δ i ( x glyph[star] ,x )   |
|-----|----------|-------------|--------------|-----------------|----------------------------|
|   1 | 0 . 00%  | 1 . 24      | 6 . 09%      | 3 . 71%         | 1 . 29%                    |
|   2 | 0 . 00%  | 0 . 25      | 1 . 22%      | 0 . 74%         | 4 . 26%                    |
|   3 | 50 . 00% | 0 . 33      | 1 . 62%      | 0 . 99%         | 1 . 01%                    |
|   4 | 50 . 00% | 1 . 67      | 8 . 22%      | 5 . 01%         | - 1 . 01%                  |

## 1.12 Generalization of the Jagannathan-Ma shrinkage approach

1. (a) Jagannathan and Ma (2003) show that the constrained portfolio is the solution of the unconstrained problem (TR-RPB, page 66):

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

where λ -and λ + are the vectors of Lagrange coefficients associated to the lower and upper bounds.

- (b) The unconstrained MV portfolio is:

<!-- formula-not-decoded -->

- (c) The constrained MV portfolio is:

<!-- formula-not-decoded -->

The Lagrange coefficients are:

<!-- formula-not-decoded -->

The implied volatilities are 17 . 14%, 20 . 00%, 25 . 00%, 24 . 52% and 16 . 82%. For the implied shrinkage correlation matrix, we obtain:

<!-- formula-not-decoded -->

- (d) If we impose that 3% ≤ x i ≤ 40%, the optimal solution becomes:

<!-- formula-not-decoded -->

The Lagrange function of the optimization problem is (TR-RPB, page 66):

<!-- formula-not-decoded -->

The first-order condition is:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

Using the portfolio obtained in Question 1(c), we have σ ( x ) = 12 . 79% whereas the marginal volatilities ∂ x σ ( x ) are equal to:

<!-- formula-not-decoded -->

It follows that the approximated value of the portfolio volatility is 12 . 82% whereas the exact value is 12 . 84%.

2. (a) The Lagrange function of the unconstrained problem is:

<!-- formula-not-decoded -->

with λ 0 ≥ 0 and λ 1 ≥ 0. The unconstrained solution x glyph[star] satisfies the following first-order conditions:

<!-- formula-not-decoded -->

If we now consider the constraints Cx ≥ D , we have:

<!-- formula-not-decoded -->

with λ 0 ≥ 0, λ 1 ≥ 0 and λ ≥ 0 . In this case, the constrained solution ˜ x satisfies the following Kuhn-Tucker conditions:

<!-- formula-not-decoded -->

To show that x glyph[star] ( µ, ˜ Σ ) is the solution of the constrained problem, we follow the same approach used in the case of lower and upper bounds (TR-RPB, page 67). We have:

<!-- formula-not-decoded -->

The Kuhn-Tucker condition min( λ, C ˜ x -D ) = 0 implies that λ glyph[latticetop] ( C ˜ x -D ) = 0. We deduce that:

<!-- formula-not-decoded -->

It proves that ˜ x is the solution of the unconstrained optimization problem with the following unconstrained Lagrange coefficients λ glyph[star] 0 = λ 0 -λ glyph[latticetop] D and λ glyph[star] 0 = λ 1 .

- (b) Because ( AB ) glyph[latticetop] = B glyph[latticetop] A glyph[latticetop] , we have:

<!-- formula-not-decoded -->

This proves that ˜ Σ is a symmetric matrix. For any vector x , we have:

<!-- formula-not-decoded -->

We first consider the case where the constraint µ glyph[latticetop] x ≥ µ glyph[star] vanishes and the optimization program corresponds to the minimum variance problem. The first-order condition is:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

Due to Cauchy-Schwarz inequality, we also have:

<!-- formula-not-decoded -->

Using the Kuhn-Tucker condition 7 , we obtain:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

where a = √ x glyph[latticetop] Σ x and b = ∣ ∣ ( x glyph[latticetop] 1 )∣ ∣ · ( λ glyph[latticetop] D + λ 0 ) 1 / 2 . If λ 0 ≥ λ glyph[latticetop] D , then x glyph[latticetop] ˜ Σ x ≥ 0 and ˜ Σ is a positive semi-definite matrix. If λ 0 &lt; λ glyph[latticetop] D , the matrix ˜ Σ may be indefinite. Let us consider a universe of three assets. Their volatilities are equal to 15%, 15% and 5% whereas the correlation matrix of asset returns is:

<!-- formula-not-decoded -->

If C = { 20% ≤ x i ≤ 80% } , the minimum variance portfolio is (20% , 20% , 60%) and the implied covariance matrix ˜ Σ is not positive semi-definite. If C = { 20% ≤ x i ≤ 50% } , the minimum variance portfolio is (25% , 25% , 50%) and the implied covariance matrix ˜ Σ is positive semi-definite. The extension to the case µ glyph[latticetop] x ≥ µ glyph[star] is straightforward because this constraint may be encompassed in the restriction set C = { x ∈ R n : Cx ≥ D } .

- (c) We have x ≥ x -and x ≤ x + . Imposing lower and upper bounds is then equivalent to:

<!-- formula-not-decoded -->

7 We have:

<!-- formula-not-decoded -->

Let λ = ( λ -, λ + ) be the lagrange coefficients associated with the constraint Cx ≥ D . We have:

<!-- formula-not-decoded -->

We deduce that the implied shrinkage covariance matrix is:

<!-- formula-not-decoded -->

We retrieve the results of Jagannathan and Ma (2003).

- (d) We write the constraints as follows:

<!-- formula-not-decoded -->

We obtain the following composition for the minimum variance portfolio:

<!-- formula-not-decoded -->

The lagrange coefficients are 0 . 043% and 0 . 134%. The implied volatilities are 15 . 29%, 20 . 21%, 25 . 00%, 24 . 46% and 15 . 00%. For the implied shrinkage correlation matrix, we obtain:

<!-- formula-not-decoded -->

3. (a) We consider the same technique used in QP problems (TR-RPB, page 302):

<!-- formula-not-decoded -->

We can then use the previous framework with:

<!-- formula-not-decoded -->

- (b) We write the constraints as follows:

<!-- formula-not-decoded -->

We obtain the following composition for the minimum variance portfolio:

<!-- formula-not-decoded -->

The lagrange coefficients are 0 . 316%, 0 . 709% and 0 . The implied volatilities are 16 . 97%, 21 . 52%, 25 . 00%, 21 . 98% and 19 . 15%. For the implied shrinkage correlation matrix, we obtain:

<!-- formula-not-decoded -->

Remark 1 The original model of Jagannathan and Ma (2003) concerns the minimum variance portfolio. Extension to mean-variance portfolios is straightforward if we consider the Markowitz constraint µ ( x ) ≥ µ glyph[star] as a special case of the general constraint Cx ≥ D treated in this exercise.

## Chapter 2

Exercises related to the risk budgeting approach

## 2.1 Risk measures

1. (a) We have (TR-RPB, page 74):

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

- (b) We assume that F is continuous. It follows that VaR ( α ) = F -1 ( α ). We deduce that:

<!-- formula-not-decoded -->

We consider the change of variable t = F ( x ). Because d t = f ( x ) d x and F ( ∞ ) = 1, we obtain:

<!-- formula-not-decoded -->

- (c) We have:

<!-- formula-not-decoded -->

The non-centered moment of order n is 1 :

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

The variance of the loss is then:

<!-- formula-not-decoded -->

x -is a scale parameter whereas θ is a parameter to control the distribution tail. We have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

We also obtain:

<!-- formula-not-decoded -->

Because θ &gt; 1, we have θ θ -1 &gt; 1 and:

<!-- formula-not-decoded -->

glyph[negationslash]

1 The moment exists if n = θ .

## (d) We have:

<!-- formula-not-decoded -->

By considering the change of variable t = σ -1 ( x -µ ), we obtain (TR-RPB, page 75):

<!-- formula-not-decoded -->

Because φ ′ ( x ) = -xφ ( x ), we have:

<!-- formula-not-decoded -->

We consider the integration by parts with u ( t ) = -t -1 and v ′ ( t ) = φ ( t ):

<!-- formula-not-decoded -->

We consider another integration by parts with u ( t ) = t -3 and v ′ ( t ) = φ ( t ):

<!-- formula-not-decoded -->

FIGURE 2.1 : Approximation of 1 -Φ( x )

<!-- image -->

We continue to use the integration by parts with v ′ ( t ) = φ ( t ). At the end, we obtain:

<!-- formula-not-decoded -->

We have represented the approximation in Figure 2.1. We finally deduce that:

<!-- formula-not-decoded -->

By using the previous expression of ES ( α ), we obtain with x =

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We deduce that ES ( α ) → VaR( α ) because:

<!-- formula-not-decoded -->

- (e) For the Gaussian distribution, the expected shortfall and the valueat-risk coincide for high confidence level α . It is not the case with the Pareto distribution, which has a fat tail. The use of the Pareto distribution can then produce risk measures which may be much higher than those based on the Gaussian distribution.
2. (a) We have (TR-RPB, page 73):

<!-- formula-not-decoded -->

We notice that:

<!-- formula-not-decoded -->

We deduce that if F 1 ( x ) ≥ F 2 ( x ), then F -1 1 ( t ) ≤ F -1 2 ( t ) and E [ L 1 ] ≤ E [ L 2 ]. We conclude that R is a coherent risk measure.

- (b) We have:

<!-- formula-not-decoded -->

Because ρ ( L 1 , L 2 ) ≤ 1, we deduce that:

<!-- formula-not-decoded -->

We have:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

If we consider the convexity property, we notice that (TR-RPB, page 73):

<!-- formula-not-decoded -->

We conclude that R is a convex risk measure.

## 3. We have:

| glyph[lscript] i            | 0     | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     |
|-----------------------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| Pr { L = glyph[lscript] i } | 0 . 2 | 0 . 1 | 0 . 1 | 0 . 1 | 0 . 1 | 0 . 1 | 0 . 1 | 0 . 1 | 0 . 1 |
| Pr { L ≤ glyph[lscript] i } | 0 . 2 | 0 . 3 | 0 . 4 | 0 . 5 | 0 . 6 | 0 . 7 | 0 . 8 | 0 . 9 | 1 . 0 |

- (a) We have VaR(50%) = 3, VaR(75%) = 6, VaR(90%) = 7 and:

<!-- formula-not-decoded -->

- (b) We have to build a bivariate distribution such that (TR-RPB, page 73):

<!-- formula-not-decoded -->

To this end, we may use the Makarov inequalities. For instance, we

may consider an ordinal sum of the copula C + for ( u 1 , u 2 ) ≤ ( α, α ) and another copula C α for ( u 1 , u 2 ) &gt; ( α, α ) to produce a bivariate distribution which does not satisfy the subadditivity property. By taking for example α = 70% and C α = C -, we obtain the following bivariate distribution 2 :

<!-- image -->

We then have:

<!-- formula-not-decoded -->

Because F -1 1 (80%) = F -1 2 (80%) = 6 and F -1 1+2 (80%) = 14, we obtain:

<!-- formula-not-decoded -->

## 2.2 Weight concentration of a portfolio

1. (a) We have represented the function y = L ( x ) in Figure 2.2. It verifies L ( x ) ≥ x and L ( x ) ≤ 1. The Gini coefficient is defined as follows (TR-RPB, page 127):

<!-- formula-not-decoded -->

2 We have p 1 ,i = Pr { L 1 = glyph[lscript] i } and p 2 ,i = Pr { L 2 = glyph[lscript] i } .

- (b) If α ≥ 0, the function L α ( x ) = x α is increasing. We have L α (1) = 1, L α ( x ) ≤ 1 and L α ( x ) ≥ x . We deduce that L α is a Lorenz curve. For the Gini index, we have:

<!-- formula-not-decoded -->

We deduce that G (0) = 1, G ( 1 2 ) = 1 / 3 et G (1) = 0. α = 0 corresponds to the perfect concentration whereas α = 1 corresponds to the perfect equality.

FIGURE 2.2 : Lorenz curve

<!-- image -->

2. (a) We have L w (0) = 0 and L w (1) = ∑ n j =1 w j = 1. If x 2 ≥ x 1 , we have L w ( x 2 ) ≥ L w ( x 2 ). L w is then a Lorenz curve. The Gini coefficient

FIGURE 2.3 : Function y = x α

<!-- image -->

is equal to:

<!-- formula-not-decoded -->

If w j = n -1 , we have:

<!-- formula-not-decoded -->

If w 1 = 1, we have:

<!-- formula-not-decoded -->

We note that that the perfect equality does not correspond to the case G = 0 except in the asymptotic case. This is why we may slightly modify the definition of L w ( x ):

<!-- formula-not-decoded -->

While the previous definition corresponds to a constant piecewise function, this one defines an affine piecewise function. In this case, the computation of the Gini index is done using a trapezoidal integration:

<!-- formula-not-decoded -->

- (b) The Herfindahl index is equal to 1 if the portfolio is concentrated in only one asset. We seek to minimize H = ∑ n i =1 w 2 i under the constraint ∑ n i =1 w i = 1. The Lagrange function is then:

<!-- formula-not-decoded -->

The first-order conditions are 2 w i -λ = 0. We deduce that w i = w j . H reaches its minimum when w i = n -1 . It corresponds to the equally weighted portfolio. In this case, we have:

<!-- formula-not-decoded -->

- (c) The statistic N is the degree of freedom or the equivalent number of equally weighted assets. For instance, if H = 0 . 5, then N = 2. It is a portfolio equivalent to two equally weighted assets.
3. (a) The minimum variance portfolio is w (4) 1 = 82 . 342%, w (4) 2 = 13 . 175%, w (4) 3 = 3 . 294%, w (4) 4 = 0 . 823% and w (4) 5 = 0 . 366%.
- (b) For each portfolio, we sort the weights in descending order. For the portfolio w (1) , we have w (1) 1 = 40%, w (1) 2 = 30%, w (1) 3 = 20%, w (1) 4 = 10% and w (1) 5 = 0%. It follows that:

<!-- formula-not-decoded -->

We also have:

<!-- formula-not-decoded -->

For the portfolios w (2) , w (3) and w (4) , we obtain H ( w (2) ) = 0 . 30, H ( w (3) ) = 0 . 25, H ( w (4) ) = 0 . 70, G ( w (2) ) = 0 . 40, G ( w (3) ) = 0 . 28 and G ( w (4) ) = 0 . 71. We have N ( w (2) ) = N ( w (1) ) = 3 . 33, N ( w (3) ) = 4 . 00 and N ( w (4) ) = 1 . 44.

- (c) All the statistics show that the least concentrated portfolio is w (3) . The most concentrated portfolio is paradoxically the minimum variance portfolio w (4) . We generally assimilate variance optimization to diversification optimization. We show in this example that diversifying in the Markowitz sense does not permit to minimize the concentration.

## 2.3 ERC portfolio

1. We note Σ the covariance matrix of asset returns.
2. (a) Let R ( x ) be a risk measure of the portfolio x . If this risk measure satisfies the Euler principle, we have (TR-RPB, page 78):

<!-- formula-not-decoded -->

We can then decompose the risk measure as a sum of asset contributions. This is why we define the risk contribution RC i of asset i as the product of the weight by the marginal risk:

<!-- formula-not-decoded -->

When the risk measure is the volatility σ ( x ), it follows that:

<!-- formula-not-decoded -->

## Introduction to Risk Parity and Budgeting

- (b) The ERC portfolio corresponds to the risk budgeting portfolio when the risk measure is the return volatility σ ( x ) and when the risk budgets are the same for all the assets (TR-RPB, page 119). It means that RC i = RC j , that is:

<!-- formula-not-decoded -->

- (c) We have:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

To compute the ERC portfolio, we may consider the following optimization program:

<!-- formula-not-decoded -->

Because we know that the ERC portfolio always exists (TR-RPB, page 108), the objective function at the optimum x glyph[star] is necessarily equal to 0. Another equivalent optimization program is to consider the L 2 norm. In this case, we have (TR-RPB, page 102):

<!-- formula-not-decoded -->

- (d) We have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

The relationship RC i = RC j becomes:

<!-- formula-not-decoded -->

It means that the weight is inversely proportional to the beta:

<!-- formula-not-decoded -->

We can use the Jacobi power algorithm (TR-RPB, page 308). Let x ( k ) be the portfolio at iteration k . We define the portfolio x ( k +1) as follows:

<!-- formula-not-decoded -->

Starting from an initial portfolio x (0) , the limit portfolio is the ERC portfolio if the algorithm converges:

<!-- formula-not-decoded -->

- (e) Starting from the EW portfolio, we obtain for the first five iterations:

| k         | k           | 0         | 1         | 2         | 3         | 4         | 5         |
|-----------|-------------|-----------|-----------|-----------|-----------|-----------|-----------|
| x ( k ) 1 | (in %)      | 33 . 3333 | 43 . 1487 | 40 . 4122 | 41 . 2314 | 40 . 9771 | 41 . 0617 |
| x ( k ) 2 | (in %)      | 33 . 3333 | 32 . 3615 | 31 . 9164 | 32 . 3529 | 32 . 1104 | 32 . 2274 |
| x ( k ) 3 | (in %)      | 33 . 3333 | 24 . 4898 | 27 . 6714 | 26 . 4157 | 26 . 9125 | 26 . 7109 |
| β 1 (     | x ( k ) )   | 0 . 7326  | 0 . 8341  | 0 . 8046  | 0 . 8147  | 0 . 8113  | 0 . 8126  |
| β 2 (     | x ( k ) )   | 0 . 9767  | 1 . 0561  | 1 . 0255  | 1 . 0397  | 1 . 0337  | 1 . 0363  |
| β 3       | ( x ( k ) ) | 1 . 2907  | 1 . 2181  | 1 . 2559  | 1 . 2405  | 1 . 2472  | 1 . 2444  |

The next iterations give the following results:

| k         | k           | 6         | 7         | 8         | 9         | 10        | 11        |
|-----------|-------------|-----------|-----------|-----------|-----------|-----------|-----------|
| x ( k ) 1 | (in %)      | 41 . 0321 | 41 . 0430 | 41 . 0388 | 41 . 0405 | 41 . 0398 | 41 . 0401 |
| x ( k ) 2 | (in %)      | 32 . 1746 | 32 . 1977 | 32 . 1878 | 32 . 1920 | 32 . 1902 | 32 . 1909 |
| x ( k ) 3 | (in %)      | 26 . 7933 | 26 . 7593 | 26 . 7734 | 26 . 7676 | 26 . 7700 | 26 . 7690 |
| β 1       | ( x ( k ) ) | 0 . 8121  | 0 . 8123  | 0 . 8122  | 0 . 8122  | 0 . 8122  | 0 . 8122  |
| β 2 (     | x ( k ) )   | 1 . 0352  | 1 . 0356  | 1 . 0354  | 1 . 0355  | 1 . 0355  | 1 . 0355  |
| β 3 (     | x ( k ) )   | 1 . 2456  | 1 . 2451  | 1 . 2453  | 1 . 2452  | 1 . 2452  | 1 . 2452  |

Finally, the algorithm converges after 14 iterations with the following stopping criteria:

<!-- formula-not-decoded -->

and we obtain the following results:

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 41 . 04% | 12 . 12% | 4 . 97% | 33 . 33%           |
|       2 | 32 . 19% | 15 . 45% | 4 . 97% | 33 . 33%           |
|       3 | 26 . 77% | 18 . 58% | 4 . 97% | 33 . 33%           |

2. (a) We have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

The ERC portfolio satisfies then:

<!-- formula-not-decoded -->

or:

<!-- formula-not-decoded -->

- (b) If β i = β j = β , we have:

<!-- formula-not-decoded -->

Because β &gt; 0, we deduce that:

<!-- formula-not-decoded -->

We conclude that the weight x i is a decreasing function of the specific volatility ˜ σ i .

- (c) If ˜ σ i = ˜ σ j = ˜ σ , we have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

We conclude that the weight x i is a decreasing function of the sensitivity β i .

- (d) We obtain the following results:

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 21 . 92% | 19 . 73% | 4 . 32% | 25 . 00%           |
|       2 | 24 . 26% | 17 . 83% | 4 . 32% | 25 . 00%           |
|       3 | 25 . 43% | 17 . 00% | 4 . 32% | 25 . 00%           |
|       4 | 28 . 39% | 15 . 23% | 4 . 32% | 25 . 00%           |

## 2.4 Computing the Cornish-Fisher value-at-risk

1. We have:

<!-- formula-not-decoded -->

Using the integration by parts formula, we obtain 3 :

<!-- formula-not-decoded -->

We deduce that E [ X 2 ] = 1, E [ X 4 ] = (2 × 2 -1) E [ X 2 ] = 3, E [ X 6 ] = (2 × 3 -1) E [ X 4 ] = 15 and E [ X 8 ] = (2 × 4 -1) E [ X 4 ] = 105. For the odd moments, we obtain:

<!-- formula-not-decoded -->

because x 2 n +1 φ ( x ) is an odd function.

2. Let C t be the value of the call option at time t . The PnL is equal to:

<!-- formula-not-decoded -->

We also have S t +1 = (1 + R t +1 ) S t with R t +1 the daily asset return. We notice that the daily volatility is equal to:

<!-- formula-not-decoded -->

3 because φ ′ ( x ) = -xφ ( x ).

We deduce that R t +1 ∼ N (0 , 2%).

- (a) We have:

<!-- formula-not-decoded -->

It follows that Π ∼ N (0 , ∆ σS t ) and:

<!-- formula-not-decoded -->

The numerical application gives VaR α = 2 . 33 dollars.

- (b) In the case of the delta-gamma approximation, we obtain:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

We have R t +1 = σX with X ∼ N (0 , 1). It follows that:

<!-- formula-not-decoded -->

because E [ X ] = 0, E [ X 2 ] = 1, E [ X 3 ] = 0 and E [ X 4 ] = 3. The standard deviation of the PnL is then:

<!-- formula-not-decoded -->

Therefore, the Gaussian approximation of the PnL is:

<!-- formula-not-decoded -->

We deduce that the Gaussian value-at-risk is:

<!-- formula-not-decoded -->

The numerical application gives VaR α = 2 . 29 dollars.

- (c) Let L = -Π be the loss. We recall that the Cornish-Fisher valueat-risk is equal to (TR-RPB, page 94):

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

and z α = Φ -1 ( α ). γ 1 et γ 2 are the skewness and excess kurtosis of the loss L . We have seen that:

<!-- formula-not-decoded -->

with X ∼ N (0 , 1). Using the results in Question 1, we have E [ X ] = E [ X 3 ] = E [ X 5 ] = E [ X 7 ] = 0, E [ X 2 ] = 1, E [ X 4 ] = 3, E [ X 6 ] = 15 and E [ X 8 ] = 105. We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

The centered moments are then:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

It follows that the skewness is:

<!-- formula-not-decoded -->

whereas the excess kurtosis is:

<!-- formula-not-decoded -->

Using the numerical values, we obtain µ ( L ) = -0 . 0400, σ ( L ) = 1 . 0016, γ 1 ( L ) = -0 . 2394, γ 2 ( L ) = 0 . 0764, z α ( γ 1 , γ 2 ) = 2 . 1466 and VaR α = 2 . 11 dollars. The value-at-risk is reduced with the CornishFisher approximation because the skewness is negative whereas the excess kurtosis is very small.

## 3. (a) We have:

<!-- formula-not-decoded -->

with ˜ A = Σ 1 / 2 A Σ 1 / 2 , ˜ X ∼ N ( ˜ µ, ˜ Σ ) , ˜ µ = Σ -1 / 2 µ and ˜ Σ = I . We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

## (b) For the moments, we obtain:

<!-- formula-not-decoded -->

It follows that the first and second centered moments are µ ( Y ) =

tr ( A Σ) and var ( Y ) = 2tr ( ( A Σ) 2 ) . For the third centered moment, we have:

<!-- formula-not-decoded -->

whereas we obtain for the fourth centered moment:

<!-- formula-not-decoded -->

The skewness is then equal to:

<!-- formula-not-decoded -->

For the excess kurtosis, we obtain:

<!-- formula-not-decoded -->

## 4. We have:

<!-- formula-not-decoded -->

where C t is the vector of option prices.

- (a) The expression of the PnL is:

<!-- formula-not-decoded -->

with ˜ ∆ the vector of delta exposures in dollars:

<!-- formula-not-decoded -->

Because R t +1 ∼ N ( 0 , Σ), it follows that Π ∼ N ( 0 , √ ˜ ∆ glyph[latticetop] Σ ˜ ∆ ) . We deduce that the Gaussian value-at-risk is:

<!-- formula-not-decoded -->

The risk contribution of option i is then equal to:

<!-- formula-not-decoded -->

- (b) In the case of the delta-gamma approximation, we obtain:

<!-- formula-not-decoded -->

with ˜ Γ the matrix of gamma exposures in dollars:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

Therefore, the Gaussian approximation of the PnL is:

<!-- formula-not-decoded -->

We deduce that the Gaussian value-at-risk is:

<!-- formula-not-decoded -->

- (c) If the portfolio is delta neutral, ∆ is equal to zero and we have:

<!-- formula-not-decoded -->

Let L = -Π be the loss. Using the formulas of Question 3(b), we obtain:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We have all the statistics to compute the Cornish-Fisher value-atrisk.

- (d) We notice that the previous formulas obtained in the multivariate case are perfectly coherent with those obtained in the univariate case. When the portfolio is not delta neutral, we could then postulate that the skewness is 4 :

<!-- formula-not-decoded -->

In fact, it is the formula obtained by Britten-Jones and Schaeffer (1999) 5 .

5. (a) Using the numerical values, we obtain µ ( L ) = -78 . 65, σ ( L ) = 88 . 04, γ 1 ( L ) = -2 . 5583 and γ 2 ( L ) = 10 . 2255. The value-at-risk is then equal to 0 for the delta approximation, 126 . 16 for the deltagamma approximation and -45 . 85 for the Cornish-Fisher approximation. We notice that we obtain an absurd result in the last case, because the distribution is far from the Gaussian distribution (high skewness and kurtosis). If we consider a smaller order expansion:

<!-- formula-not-decoded -->

the value-at-risk is equal to 171 . 01.

4 You may easily verify that we obtained this formula in the case n = 2 by developing the different polynomials.

5 Britten-Jones M. and Schaeffer S.M. (1999), Non-Linear Value-at-Risk, European Finance Review , 2(2), pp. 167-187.

- (b) In this case, we obtain 126 . 24 for the delta approximation, 161 . 94 for the delta-gamma approximation and -207 . 84 for the CornishFisher approximation. For the delta approximation, the risk decomposition is:

| Option   | x i     | MR i   | RC i     | RC glyph[star] i   |
|----------|---------|--------|----------|--------------------|
| 1        | 50 . 00 | 0 . 86 | 42 . 87  | 33 . 96%           |
| 2        | 20 . 00 | 0 . 77 | 15 . 38  | 12 . 19%           |
| 3        | 30 . 00 | 2 . 27 | 67 . 98  | 53 . 85%           |
| VaR α    |         |        | 126 . 24 | 100 . 00%          |

For the delta-gamma approximation, we have:

| Option   | x i     | MR i   | RC i     | RC glyph[star] i   |
|----------|---------|--------|----------|--------------------|
| 1        | 50 . 00 | 4 . 06 | 202 . 92 | 125 . 31%          |
| 2        | 20 . 00 | 1 . 18 | 23 . 62  | 14 . 59%           |
| 3        | 30 . 00 | 1 . 04 | 31 . 10  | 19 . 21%           |
| VaR α    |         |        | 161 . 94 | 159 . 10%          |

We notice that the delta-gamma approximation does not satisfy the Euler decomposition. Finally, we obtain the following ERC portfolio:

| Option   | x i      | MR i     | RC i     | RC glyph[star] i   |
|----------|----------|----------|----------|--------------------|
| 1        | 42 . 38  | 0 . 90   | 38 . 35  | 33 . 33%           |
| 2        | 37 . 16  | 1 . 03   | 38 . 35  | 33 . 33%           |
| 3        | 20 . 46  | 1 . 87   | 38 . 35  | 33 . 33%           |
| VaR α    | 115 . 05 | 115 . 05 | 115 . 05 | 115 . 05           |

## 2.5 Risk budgeting when risk budgets are not strictly positive

1. (a) We obtain the following portfolio:

| Solution                         | 1                                  | 2                                  | 3                                  | 4                                | 5                               | 6                                | σ ( x )   |
|----------------------------------|------------------------------------|------------------------------------|------------------------------------|----------------------------------|---------------------------------|----------------------------------|-----------|
| S 1 x i MR RC i RC glyph[star] i | 20 . 29% 16 . 85% 3 . 42% 40 . 00% | 15 . 95% 16 . 07% 2 . 56% 30 . 00% | 20 . 82% 12 . 31% 2 . 56% 30 . 00% | 14 . 88% 0 . 00% 0 . 00% 0 . 00% | 9 . 97% 0 . 00% 0 . 00% 0 . 00% | 18 . 08% 0 . 00% 0 . 00% 0 . 00% | 8 . 55%   |

We notice that the last three assets have a positive weight ( x i &gt; 0) and a marginal risk equal to zero ( MR i = 0). We deduce that the number of solutions is 2 3 = 8 (TR-RPB, page 110).

- (b) We obtain the following portfolio:

| Solution        | 1                         | 2                         | 3                         | 4                         | 5                         | 6                         | σ ( x )   |
|-----------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|-----------|
| S 2 x i MR RC i | 33 . 77% 19 . 03% 6 . 43% | 29 . 05% 16 . 59% 4 . 82% | 37 . 18% 12 . 96% 4 . 82% | 0 . 00% - 4 . 54% 0 . 00% | 0 . 00% - 1 . 55% 0 . 00% | 0 . 00% - 2 . 39% 0 . 00% | 16 . 07%  |

We notice that the marginal risk of the assets that have a nil weight is negative. We confirm that that the number of solutions is 2 3 = 8 (TR-RPB, page 110).

- (c) We obtain the six other solutions reported in Table 2.1.

TABLE 2.1 : The six other RB portfolios

| Solution   | Solution         | 1        | 2        | 3        | 4         | 5         | 6         | σ ( x )   |
|------------|------------------|----------|----------|----------|-----------|-----------|-----------|-----------|
|            | x i              | 25 . 57% | 21 . 56% | 28 . 38% | 24 . 49%  | 0 . 00%   | 0 . 00%   | 11 . 55%  |
|            | MR i             | 18 . 07% | 16 . 08% | 12 . 21% | 0 . 00%   | - 0 . 99% | - 1 . 88% | 11 . 55%  |
|            | RC i             | 4 . 62%  | 3 . 47%  | 3 . 47%  | 0 . 00%   | 0 . 00%   | 0 . 00%   | 11 . 55%  |
|            | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00%   | 0 . 00%   | 0 . 00%   | 11 . 55%  |
|            | x i              | 27 . 27% | 23 . 15% | 29 . 60% | 0 . 00%   | 19 . 98%  | 0 . 00%   | 12 . 71%  |
|            | MR i             | 18 . 64% | 16 . 47% | 12 . 88% | - 4 . 12% | 0 . 00%   | - 2 . 43% | 12 . 71%  |
|            | RC i             | 5 . 08%  | 3 . 81%  | 3 . 81%  | 0 . 00%   | 0 . 00%   | 0 . 00%   | 12 . 71%  |
|            | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00%   | 0 . 00%   | 0 . 00%   | 12 . 71%  |
|            | x i              | 25 . 42% | 20 . 34% | 25 . 95% | 0 . 00%   | 0 . 00%   | 28 . 29%  | 11 . 22%  |
|            | MR i             | 17 . 66% | 16 . 55% | 12 . 98% | - 3 . 93% | - 1 . 62% | 0 . 00%   | 11 . 22%  |
|            | RC i             | 4 . 49%  | 3 . 37%  | 3 . 37%  | 0 . 00%   | 0 . 00%   | 0 . 00%   | 11 . 22%  |
|            | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00%   | 0 . 00%   | 0 . 00%   | 11 . 22%  |
|            | x i              | 23 . 31% | 19 . 49% | 25 . 61% | 20 . 76%  | 10 . 84%  | 0 . 00%   | 10 . 42%  |
|            | MR i             | 17 . 88% | 16 . 03% | 12 . 21% | 0 . 00%   | 0 . 00%   | - 1 . 94% | 10 . 42%  |
|            | RC i             | 4 . 17%  | 3 . 13%  | 3 . 13%  | 0 . 00%   | 0 . 00%   | 0 . 00%   | 10 . 42%  |
|            | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00%   | 0 . 00%   | 0 . 00%   | 10 . 42%  |
|            | x i              | 22 . 14% | 17 . 61% | 23 . 05% | 17 . 89%  | 0 . 00%   | 19 . 32%  | 9 . 46%   |
|            | MR i             | 17 . 09% | 16 . 11% | 12 . 31% | 0 . 00%   | - 1 . 11% | 0 . 00%   | 9 . 46%   |
|            | RC i             | 3 . 78%  | 2 . 84%  | 2 . 84%  | 0 . 00%   | 0 . 00%   | 0 . 00%   | 9 . 46%   |
|            | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00%   | 0 . 00%   | 0 . 00%   | 9 . 46%   |
|            | x i              | 21 . 71% | 17 . 09% | 21 . 77% | 0 . 00%   | 15 . 37%  | 24 . 05%  | 9 . 36%   |
|            | MR i             | 17 . 25% | 16 . 44% | 12 . 90% | - 3 . 49% | 0 . 00%   | 0 . 00%   | 9 . 36%   |
|            | RC i             | 3 . 75%  | 2 . 81%  | 2 . 81%  | 0 . 00%   | 0 . 00%   | 0 . 00%   | 9 . 36%   |
|            | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00%   | 0 . 00%   | 0 . 00%   | 9 . 36%   |

## 2. (a) We obtain the following portfolio:

| Solution      | 1                         | 2                         | 3                         | 4                       | 5                         | 6                       | σ ( x )   |
|---------------|---------------------------|---------------------------|---------------------------|-------------------------|---------------------------|-------------------------|-----------|
| S 1 x i MR RC | 33 . 77% 19 . 03% 6 . 43% | 29 . 05% 16 . 59% 4 . 82% | 37 . 18% 12 . 96% 4 . 82% | 0 . 00% 4 . 54% 0 . 00% | 0 . 00% - 1 . 55% 0 . 00% | 0 . 00% 2 . 39% 0 . 00% | 16 . 07%  |

There is only one asset such that that the weight is zero ( x i = 0) and the marginal risk is negative ( MR i &lt; 0). We deduce that the number of solutions is 2 1 = 2 (TR-RPB, page 110).

## (b) The second solution is:

| Solution      | 1                         | 2                         | 3                         | 4                       | 5                        | 6                       | σ ( x )   |
|---------------|---------------------------|---------------------------|---------------------------|-------------------------|--------------------------|-------------------------|-----------|
| S 2 x i MR RC | 27 . 27% 18 . 64% 5 . 08% | 23 . 15% 16 . 47% 3 . 81% | 29 . 60% 12 . 88% 3 . 81% | 0 . 00% 4 . 12% 0 . 00% | 19 . 98% 0 . 00% 0 . 00% | 0 . 00% 2 . 43% 0 . 00% | 12 . 71%  |

3. (a) All the correlations are positive. We deduce that there is only one solution (TR-RPB, page 101).
2. (b) We obtain the following portfolio:
4. We obtain now:

| Solution   | 1                | 2        | 3        |          | 4       | 5       | 6       | σ ( x )   |
|------------|------------------|----------|----------|----------|---------|---------|---------|-----------|
| S 1 x i    | 33 . 78%         | 29 . 05% | 37 . 17% | 0 . 00%  | 0 . 00% | 0 . 00% | 16 .    | 07%       |
| S 1 x i    | MR i             | 19 . 03% | 16 . 59% | 12 . 96% | 4 . 54% | 1 . 55% | 2 . 39% | 07%       |
| S 1 x i    | RC i             | 6 . 43%  | 4 . 82%  | 4 . 82%  | 0 . 00% | 0 . 00% | 0 . 00% | 07%       |
| S 1 x i    | RC glyph[star] i | 40 . 00% | 30 . 00% | 30 . 00% | 0 . 00% | 0 . 00% | 0 . 00% | 07%       |

| Solution                         | 1                                  | 2                                  | 3                                  |                                   | 4 5                               | 6                                 | σ ( x )   |
|----------------------------------|------------------------------------|------------------------------------|------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------|
| S 1 x i MR RC i RC glyph[star] i | 33 . 77% 19 . 03% 6 . 43% 40 . 00% | 29 . 05% 16 . 59% 4 . 82% 30 . 00% | 37 . 17% 12 . 96% 4 . 82% 30 . 00% | 0 . 00% - 0 . 61% 0 . 00% 0 . 00% | 0 . 00% - 0 . 31% 0 . 00% 0 . 00% | 0 . 00% - 0 . 48% 0 . 00% 0 . 00% | 16 . 07%  |

We deduce that there are many solutions.

Remark 2 This last question has been put in the wrong way. In fact, we wanted to show that the number of solutions depends on the correlation coefficients, but also on the values taken by the volatilities. If one or more assets which are not risk budgeted ( b i = 0 ) present a negative correlation with the assets which are risk budgeted ( b i &gt; 0 ), the solution may not be unique. The number of solutions will depend on the anti-correlation strength and on the volatility level. If the volatilities of the assets which are not risk budgeted are very different from the other volatilities, the solution may be unique, because the diversification effect is small.

## 2.6 Risk parity and factor models

1. (a) We have:

<!-- formula-not-decoded -->

The normalized risk decomposition with common and specific factors is then:

<!-- formula-not-decoded -->

with c i,j = A 2 i,j ω 2 j /σ 2 i and ˜ c i = ˜ σ 2 i /σ 2 i . We obtain the following results:

|   i | σ i      | c i, 1   | c i, 2   | c i, 3   | ∑ 3 j =1 c i,j   | ˜ c i    |
|-----|----------|----------|----------|----------|------------------|----------|
|   1 | 18 . 89% | 90 . 76% | 0 . 28%  | 4 . 48%  | 95 . 52%         | 4 . 48%  |
|   2 | 22 . 83% | 92 . 90% | 1 . 20%  | 1 . 11%  | 95 . 20%         | 4 . 80%  |
|   3 | 25 . 39% | 89 . 33% | 0 . 35%  | 0 . 40%  | 90 . 07%         | 9 . 93%  |
|   4 | 17 . 68% | 81 . 89% | 0 . 08%  | 10 . 03% | 92 . 00%         | 8 . 00%  |
|   5 | 14 . 91% | 44 . 99% | 2 . 81%  | 7 . 20%  | 55 . 01%         | 44 . 99% |
|   6 | 28 . 98% | 93 . 38% | 0 . 48%  | 0 . 30%  | 94 . 16%         | 5 . 84%  |

We notice that individual risks are mainly concentrated in the first factor. We may then assimilate this factor as a market risk factor. The expression of the correlation is:

<!-- formula-not-decoded -->

We obtain:

<!-- formula-not-decoded -->

78

## Introduction to Risk Parity and Budgeting

- (b) We obtain:

<!-- formula-not-decoded -->

The number of assets n is larger than the number of risk factors m . We deduce that the Moore-Penrose inverse A + can be written as the OLS projector:

<!-- formula-not-decoded -->

We obtain:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

By construction, we have:

<!-- formula-not-decoded -->

- (c) The weights y and ˜ y are equal to:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We have (TR-RPB, page 141):

<!-- formula-not-decoded -->

where x c = B + y is the exposure to common factors and x s = ˜ B + ˜ y is the exposure to specific factors. We then obtain:

| x i       | x i,c     | x i,s      |
|-----------|-----------|------------|
| 20 . 000% | 20 . 033% | - 0 . 033% |
| 10 . 000% | 5 . 159%  | 4 . 841%   |
| 15 . 000% | 18 . 234% | - 3 . 234% |
| 5 . 000%  | 2 . 256%  | 2 . 744%   |
| 30 . 000% | 23 . 839% | 6 . 161%   |
| 20 . 000% | 24 . 779% | - 4 . 779% |

## (d) We recall that (TR-RPB, page 142):

<!-- formula-not-decoded -->

We deduce that:

| Factor   | y j       | MR j      | RC j     | RC glyph[star] j   |
|----------|-----------|-----------|----------|--------------------|
| F 1      | 94 . 00%  | 20 . 02%  | 18 . 81% | 97 . 95%           |
| F 2      | 10 . 00%  | 1 . 09%   | 0 . 11%  | 0 . 57%            |
| F 3      | 17 . 50%  | 1 . 27%   | 0 . 22%  | 1 . 15%            |
| ˜ F 1    | 1 . 44%   | - 0 . 20% | 0 . 00%  | - 0 . 01%          |
| ˜ F 2    | 9 . 52%   | 0 . 50%   | 0 . 05%  | 0 . 25%            |
| ˜ F 3    | - 3 . 09% | - 0 . 62% | 0 . 02%  | 0 . 10%            |
| σ ( x )  |           |           | 19 . 21% |                    |

## (e) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

with D ′ = 0 and:

We obtain:

| Factor   | y j      | MR j     | RC j     | RC glyph[star] j   |
|----------|----------|----------|----------|--------------------|
| F 1      | 94 . 00% | 17 . 23% | 16 . 19% | 84 . 30%           |
| F 2      | 10 . 00% | 0 . 22%  | 0 . 02%  | 0 . 11%            |
| F 3      | 17 . 50% | 0 . 42%  | 0 . 07%  | 0 . 38%            |
| F 4      | 20 . 00% | 2 . 38%  | 0 . 48%  | 2 . 48%            |
| F 5      | 10 . 00% | 2 . 71%  | 0 . 27%  | 1 . 41%            |
| F 6      | 15 . 00% | 3 . 37%  | 0 . 51%  | 2 . 64%            |
| F 7      | 5 . 00%  | 1 . 82%  | 0 . 09%  | 0 . 47%            |
| F 8      | 30 . 00% | 2 . 77%  | 0 . 83%  | 4 . 33%            |
| F 9      | 20 . 00% | 3 . 73%  | 0 . 75%  | 3 . 88%            |
| σ ( x )  | 19 . 21% | 19 . 21% | 19 . 21% | 19 . 21%           |

We don't find the same results for the risk decomposition with respect to the common factors. This is normal because we face an identification problem. Other parameterizations may induce other results. By considering the specific factors as common factors, we reduce the part explained by the common factors. Indeed, the identification problem becomes less and less important when n/m tends to ∞ .

2. (a) If we consider the optimization problem defined in TR-RPB on page 144, we obtain:

| Factor   | y j        | MR j      | RC j     | RC glyph[star] j   |
|----------|------------|-----------|----------|--------------------|
| F 1      | 70 . 11%   | 18 . 05%  | 12 . 66% | 78 . 72%           |
| F 2      | 37 . 06%   | 3 . 39%   | 1 . 26%  | 7 . 81%            |
| F 3      | 39 . 44%   | 3 . 30%   | 1 . 30%  | 8 . 10%            |
| ˜ F 1    | 1 . 11%    | - 0 . 26% | 0 . 00%  | - 0 . 02%          |
| ˜ F 2    | 32 . 42%   | 2 . 11%   | 0 . 68%  | 4 . 25%            |
| ˜ F 3    | - 12 . 88% | - 1 . 42% | 0 . 18%  | 1 . 14%            |
| σ ( x )  | 16 . 08%   |           |          |                    |

We see that it is not possible to target a risk contribution of 10% for the second and third risk factors, because the first factor explains most of the risk of long-only portfolios. To have a smaller sensibility to the first risk factor, we need to consider a long-short portfolio.

- (b) In terms of risk factors, we obtain:

| Factor   | y j        | MR j      | RC j      | RC glyph[star] j   |
|----------|------------|-----------|-----------|--------------------|
| F 1      | 27 . 63%   | 6 . 72%   | 1 . 86%   | 10 . 00%           |
| F 2      | 107 . 39%  | 6 . 92%   | 7 . 43%   | 40 . 00%           |
| F 3      | 107 . 23%  | 6 . 93%   | 7 . 43%   | 40 . 00%           |
| ˜ F 1    | 24 . 27%   | - 0 . 09% | - 0 . 02% | - 0 . 12%          |
| ˜ F 2    | 38 . 77%   | 3 . 58%   | 1 . 39%   | 7 . 47%            |
| ˜ F 3    | - 21 . 45% | - 2 . 29% | 0 . 49%   | 2 . 65%            |
| σ ( x )  |            |           | 18 . 57%  |                    |

We deduce the following RB portfolio:

| Asset   | x i        | MR i     | RC i      | RC glyph[star] i   |
|---------|------------|----------|-----------|--------------------|
| 1       | 33 . 52%   | 7 . 21%  | 2 . 42%   | 13 . 01%           |
| 2       | - 64 . 47% | 3 . 85%  | - 2 . 48% | - 13 . 36%         |
| 3       | - 16 . 81% | 6 . 87%  | - 1 . 16% | - 6 . 22%          |
| 4       | - 12 . 44% | 2 . 15%  | - 0 . 27% | - 1 . 44%          |
| 5       | 139 . 75%  | 13 . 08% | 18 . 27%  | 98 . 42%           |
| 6       | 20 . 45%   | 8 . 71%  | 1 . 78%   | 9 . 60%            |
| σ ( x ) |            |          | 18 . 57%  |                    |

- (c) In terms of risk factors, we obtain:

| Factor   | y j        | MR j      | RC j      | RC glyph[star] j   |
|----------|------------|-----------|-----------|--------------------|
| F 1      | 23 . 53%   | 4 . 87%   | 1 . 15%   | 5 . 00%            |
| F 2      | 220 . 92%  | 9 . 33%   | 20 . 62%  | 90 . 00%           |
| F 3      | 40 . 05%   | 2 . 86%   | 1 . 15%   | 5 . 00%            |
| ˜ F 1    | 71 . 12%   | 0 . 27%   | 0 . 19%   | 0 . 83%            |
| ˜ F 2    | - 12 . 15% | 2 . 59%   | - 0 . 32% | - 1 . 38%          |
| ˜ F 3    | - 12 . 20% | - 1 . 04% | 0 . 13%   | 0 . 56%            |
| σ ( x )  |            |           | 22 . 91%  |                    |

We deduce the following RB portfolio:

| Asset   | x i         | MR i     | RC i      | RC glyph[star] i   |
|---------|-------------|----------|-----------|--------------------|
| 1       | - 1 . 43%   | 3 . 76%  | - 0 . 05% | - 0 . 24%          |
| 2       | - 164 . 36% | 1 . 18%  | - 1 . 95% | - 8 . 50%          |
| 3       | - 56 . 24%  | 2 . 86%  | - 1 . 61% | - 7 . 02%          |
| 4       | 73 . 59%    | 3 . 55%  | 2 . 61%   | 11 . 39%           |
| 5       | 148 . 43%   | 10 . 30% | 15 . 28%  | 66 . 69%           |
| 6       | 100 . 02%   | 8 . 63%  | 8 . 63%   | 37 . 67%           |
| σ ( x ) | 22 . 91%    |          |           |                    |

- (d) In terms of risk factors, we obtain:

| Factor   | y j       | MR j      | RC j      | RC glyph[star] j   |
|----------|-----------|-----------|-----------|--------------------|
| F 1      | 26 . 73%  | 4 . 70%   | 1 . 26%   | 5 . 00%            |
| F 2      | 43 . 70%  | 2 . 87%   | 1 . 26%   | 5 . 00%            |
| F 3      | 239 . 40% | 9 . 44%   | 22 . 60%  | 90 . 00%           |
| ˜ F 1    | 70 . 84%  | 0 . 27%   | 0 . 19%   | 0 . 77%            |
| ˜ F 2    | 14 . 03%  | 1 . 92%   | 0 . 27%   | 1 . 07%            |
| ˜ F 3    | 26 . 81%  | - 1 . 72% | - 0 . 46% | - 1 . 84%          |
| σ ( x )  |           |           | 25 . 12%  |                    |

We deduce the following RB portfolio:

| Asset   | x i        | MR i      | RC i      | RC glyph[star] i   |
|---------|------------|-----------|-----------|--------------------|
| 1       | 162 . 53%  | 7 . 83%   | 12 . 73%  | 50 . 67%           |
| 2       | - 82 . 45% | 1 . 81%   | - 1 . 50% | - 5 . 96%          |
| 3       | 17 . 99%   | 6 . 66%   | 1 . 20%   | 4 . 77%            |
| 4       | - 91 . 93% | - 1 . 74% | 1 . 60%   | 6 . 35%            |
| 5       | 120 . 33%  | 10 . 19%  | 12 . 26%  | 48 . 80%           |
| 6       | - 26 . 47% | 4 . 40%   | - 1 . 16% | - 4 . 64%          |
| σ ( x ) | 25 . 12%   | 25 . 12%  | 25 . 12%  | 25 . 12%           |

- (e) To be exposed to the second factor, we use a portfolio which is long on the first three assets and short on the last three assets. This result is coherent with the matrix A . We obtain a similar result if we want to be exposed to the third asset. Nevertheless, the figures of risk contributions may be confusing. We might have thought that the risk was split between the long leg and the short leg. It is not the case. Nonetheless, this is normal because if the risk is perfectly split between the long leg and the short leg, the risk exposure to this factor vanishes!

## 2.7 Risk allocation with the expected shortfall risk measure

1. (a) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

with µ ( x ) = x glyph[latticetop] µ and σ ( x ) = √ x glyph[latticetop] Σ x .

- (b) The expected shortfall ES α ( L ) is the average of value-at-risks at level α and higher:

<!-- formula-not-decoded -->

We know that the value-at-risk is (TR-RPB, page 74):

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

where u -= -µ ( x ) + σ ( x ) Φ -1 ( α ). With the change of variable t = σ ( x ) -1 ( u + µ ( x )), we obtain:

<!-- formula-not-decoded -->

The expected shortfall of portfolio x is then (TR-RPB, page 75):

<!-- formula-not-decoded -->

- (c) The vector of marginal risk is defined as follows (TR-RPB, page 80):

<!-- formula-not-decoded -->

We deduce that the risk contribution RC i of the asset i is:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

The expected shortfall then verifies the Euler allocation principle (TR-RPB, page 78).

## 2. (a) We have:

| Asset      | x i      | MR i      | RC i      | RC glyph[star] i   |
|------------|----------|-----------|-----------|--------------------|
| 1          | 30 . 00% | 18 . 40%  | 5 . 52%   | 45 . 57%           |
| 2          | 30 . 00% | 22 . 95%  | 6 . 89%   | 56 . 84%           |
| 3          | 40 . 00% | - 0 . 73% | - 0 . 29% | - 2 . 41%          |
| ES α ( x ) | 12 . 11% | 12 . 11%  | 12 . 11%  | 12 . 11%           |

## (b) The ERC portfolio is:

| Asset      | x i      | MR i     | RC i    | RC glyph[star] i   |
|------------|----------|----------|---------|--------------------|
| 1          | 18 . 53% | 14 . 83% | 2 . 75% | 33 . 33%           |
| 2          | 18 . 45% | 14 . 89% | 2 . 75% | 33 . 33%           |
| 3          | 63 . 02% | 4 . 36%  | 2 . 75% | 33 . 33%           |
| ES α ( x ) | 8 . 24%  | 8 . 24%  | 8 . 24% | 8 . 24%            |

- (c) If the risk budgets are equal to b = (70% , 20% , 10%), we obtain:

| Asset      | x i      | MR i     | RC i     | RC glyph[star] i   |
|------------|----------|----------|----------|--------------------|
| 1          | 33 . 16% | 21 . 57% | 7 . 15%  | 70 . 00%           |
| 2          | 15 . 91% | 12 . 85% | 2 . 04%  | 20 . 00%           |
| 3          | 50 . 93% | 2 . 01%  | 1 . 02%  | 10 . 00%           |
| ES α ( x ) | 10 . 22% | 10 . 22% | 10 . 22% | 10 . 22%           |

## (d) We have:

| Asset      | x i        | MR i      | RC i     | RC glyph[star] i   |
|------------|------------|-----------|----------|--------------------|
| 1          | 80 . 00%   | 21 . 54%  | 17 . 24% | 57 . 93%           |
| 2          | 50 . 00%   | 21 . 49%  | 10 . 75% | 36 . 12%           |
| 3          | - 30 . 00% | - 5 . 89% | 1 . 77%  | 5 . 94%            |
| ES α ( x ) | 29 . 75%   | 29 . 75%  | 29 . 75% | 29 . 75%           |

We notice that the risk contributions are all positive even if we consider a long-short portfolio. We can therefore think that there may be several solutions to the risk budgeting problem if we consider long-short portfolios.

- (e) Here is a long-short ERC portfolio:

| Asset      | x i        | MR i       | RC i     | RC glyph[star] i   |
|------------|------------|------------|----------|--------------------|
| 1          | 38 . 91%   | 13 . 22%   | 5 . 14%  | 33 . 33%           |
| 2          | - 21 . 02% | - 24 . 47% | 5 . 14%  | 33 . 33%           |
| 3          | 82 . 11%   | 6 . 26%    | 5 . 14%  | 33 . 33%           |
| ES α ( x ) | 15 . 43%   | 15 . 43%   | 15 . 43% | 15 . 43%           |

Nevertheless, this solution is not unique. For instance, here is another long-short ERC portfolio:

| Asset      | x i        | MR i       | RC i     | RC glyph[star] i   |
|------------|------------|------------|----------|--------------------|
| 1          | - 58 . 65% | - 23 . 04% | 13 . 51% | 33 . 33%           |
| 2          | - 40 . 03% | - 33 . 75% | 13 . 51% | 33 . 33%           |
| 3          | 198 . 68%  | 6 . 80%    | 13 . 51% | 33 . 33%           |
| ES α ( x ) | 40 . 53%   | 40 . 53%   | 40 . 53% | 40 . 53%           |

- (f) Here are three long-short portfolios that satisfy the risk budgets b = (70% , 20% , 10%):
- (g) Contrary to the long-only case, the RB portfolio may not be unique when the portfolio is long-short.
3. (a) We have:

| Solution   | Asset            | x i                           | MR i                        | RC i                              | RC glyph[star] i           |
|------------|------------------|-------------------------------|-----------------------------|-----------------------------------|----------------------------|
| S 1        | 1 2 3 ES α ( x ) | 115 . 31% 45 . 56% - 60 . 87% | 23 . 56% 17 . 04% - 6 . 38% | 27 . 17% 7 . 76% 3 . 88% 38 . 81% | 70 . 00% 20 . 00% 10 . 00% |
| S 2        | 1 2 3 ES α ( x ) | 60 . 76% - 20 . 82% 60 . 07%  | 20 . 97% - 17 . 48% 3 . 03% | 12 . 74% 3 . 64% 1 . 82% 18 . 20% | 70 . 00% 20 . 00% 10 . 00% |
| S 3        | 1 2 3 ES α ( x ) | - 72 . 96% 54 . 53% 118 . 43% | - 24 . 32% 9 . 30% 2 . 14%  | 17 . 74% 5 . 07% 2 . 53% 25 . 34% | 70 . 00% 20 . 00% 10 . 00% |

<!-- formula-not-decoded -->

with L i = -x i R i . We know that (TR-RPB, page 85):

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (b) We know that the random vector ( R,R ( x )) has a multivariate normal distribution:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

Let I = E [ R i · 1 { R ( x ) ≤ -VaR α ( L ) } ]. We note f the density function of the random vector ( R i , R ( x )) and ρ = Σ -1 / 2 i,i ( x glyph[latticetop] Σ x ) -1 / 2 (Σ x ) i the correlation between R i and R ( x ). It follows that:

<!-- formula-not-decoded -->

Let t = ( r -µ i ) / √ Σ i,i and u = ( s -x glyph[latticetop] µ ) / √ x glyph[latticetop] Σ x . We deduce that 6 :

<!-- formula-not-decoded -->

By considering the change of variables ( t, u ) = ϕ ( t, v ) such that u = ρt + √ 1 -ρ 2 v , we obtain 7 :

<!-- formula-not-decoded -->

where the bound g ( t ) is defined as follows:

<!-- formula-not-decoded -->

6 Because we have Φ -1 (1 -α ) = -Φ -1 ( α

7 We use the fact that d t d v = 1 -ρ 2 d t d u matrix containing the partial derivatives Dϕ is √ 1 -ρ 2 .

). √ because the determinant of the Jacobian

For the first integral, we have 8 :

<!-- formula-not-decoded -->

The computation of the second integral I 2 is a little bit more tedious. Integration by parts with the derivative function tφ ( t ) gives:

<!-- formula-not-decoded -->

We could then deduce the value of I :

<!-- formula-not-decoded -->

We finally obtain that:

<!-- formula-not-decoded -->

We obtain the same expression as found in Question 1(c).

- (c) We have

<!-- formula-not-decoded -->

Let R i,t be the asset return for the observation t . The portfolio return is then R t ( x ) = ∑ n i =1 x i R i,t at time t . We note R j : T ( x ) the j th order statistic. The estimated value-at-risk is then:

<!-- formula-not-decoded -->

8 We use the fact that:

<!-- formula-not-decoded -->

We deduce that the estimated risk contribution is:

<!-- formula-not-decoded -->

(d) We note RC ( j ) i the estimated risk contribution of the asset i for the simulation j :

<!-- formula-not-decoded -->

where R ( j ) i,t is the simulated value of R i,t for the simulation j . We consider one million of simulated observations 9 and 100 Monte Carlo replications. We estimate the risk contribution as the average of RC ( j ) i :

<!-- formula-not-decoded -->

Using the numerical values of the parameters, we obtain the following results:

| Asset      | x i      | MR i     | RC i     | RC glyph[star] i   |
|------------|----------|----------|----------|--------------------|
| 1          | 30 . 00% | 29 . 12% | 8 . 74%  | 25 . 91%           |
| 2          | 30 . 00% | 36 . 48% | 10 . 94% | 32 . 46%           |
| 3          | 40 . 00% | 35 . 11% | 14 . 04% | 41 . 63%           |
| ES α ( x ) | 33 . 73% | 33 . 73% | 33 . 73% | 33 . 73%           |

If ν i →∞ , we have:

<!-- formula-not-decoded -->

One would think that this numerical application is very close to the one given in Question 2(a). However, we obtain very different risk contributions. When we assume that asset returns are Gaussian, the risk contribution of the third asset is negative ( RC glyph[star] i = -2 . 41%) whereas the third asset is the main contributor here ( RC glyph[star] i = 41 . 63%). It is due to the fat tail effect of the Student t distribution. This effect also explains why the expected shortfall has been multiplied by a factor greater than 2.

9 It means that T = 1000000.

## 2.8 ERC optimization problem

1. (a) The weights of the three portfolios are:
2. (b) The Lagrange function is:

|   Asset | MV       | ERC      | EW       |
|---------|----------|----------|----------|
|       1 | 87 . 51% | 37 . 01% | 25 . 00% |
|       2 | 4 . 05%  | 24 . 68% | 25 . 00% |
|       3 | 4 . 81%  | 20 . 65% | 25 . 00% |
|       4 | 3 . 64%  | 17 . 66% | 25 . 00% |

<!-- formula-not-decoded -->

We deduce that an equivalent optimization problem is:

<!-- formula-not-decoded -->

We notice a strong difference between the two problems because they don't use the same control variable. However, the control variable c of the first problem may be deduced from the solution of the second problem:

<!-- formula-not-decoded -->

We also know that (TR-RPB, page 131):

<!-- formula-not-decoded -->

where c -= ∑ n i =1 ln ( x mv ) i and c + = -n ln n . It follows that:

<!-- formula-not-decoded -->

If c ∈ ] c -, c + [, there exists a scalar λ c &gt; 0 such that:

<!-- formula-not-decoded -->

- (c) For a given value λ c ∈ [0 , + ∞ [, we solve numerically the second problem and find the optimized portfolio ˜ x glyph[star] ( λ c ). Then, we calculate c = ∑ n i =1 ln ˜ x glyph[star] i ( λ c ) and deduce that x glyph[star] ( c ) = ˜ x glyph[star] ( λ c ). We finally obtain σ ( x glyph[star] ( c )) = σ (˜ x glyph[star] ( λ c )) and I glyph[star] ( x glyph[star] ( c )) = I glyph[star] (˜ x glyph[star] ( λ c )). The relationships between λ c , c , I glyph[star] ( x glyph[star] ( c )) and σ ( x glyph[star] ( c )) are reported in Figure 2.4.
- (d) If we consider I glyph[star] ( RC ) in place of σ ( x glyph[star] ( c )), we obtain Figure 2.5.
- (e) In Figure 2.6, we have reported the relationship between σ ( x glyph[star] ( c )) and I glyph[star] ( RC ). The ERC portfolio satisfies the equation I glyph[star] ( RC ) = n .
2. (a) Let us consider the optimization problem when we impose the constraint 1 glyph[latticetop] x = 1. The first-order condition is:

FIGURE 2.4 : Relationship between λ c , c , I glyph[star] ( x glyph[star] ( c )) and σ ( x glyph[star] ( c ))

<!-- image -->

<!-- formula-not-decoded -->

Because x i &gt; 0, we deduce that λ i = 0 and:

<!-- formula-not-decoded -->

FIGURE 2.5 : Relationship between λ c , c , I glyph[star] ( x glyph[star] ( c )) and I glyph[star] ( RC )

<!-- image -->

FIGURE 2.6 : Relationship between σ ( x glyph[star] ( c )) and I glyph[star] ( RC )

<!-- image -->

## Introduction to Risk Parity and Budgeting

If this solution corresponds to the ERC portfolio, we obtain:

<!-- formula-not-decoded -->

glyph[negationslash]

If λ 0 = 0, we deduce that:

<!-- formula-not-decoded -->

It corresponds to the EW portfolio meaning that the assumption RC i = RC j is false.

- (b) If c is equal to -10, we obtain the following results:
- (c) If c is equal to 0, we obtain the following results:
- (d) In this case, the first-order condition is:

| Asset   | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
| 1       | 12 . 65% | 7 . 75%  | 0 . 98% | 25 . 00%           |
| 2       | 8 . 43%  | 11 . 63% | 0 . 98% | 25 . 00%           |
| 3       | 7 . 06%  | 13 . 89% | 0 . 98% | 25 . 00%           |
| 4       | 6 . 03%  | 16 . 25% | 0 . 98% | 25 . 00%           |
| σ ( x ) |          |          | 3 . 92% |                    |

| Asset   | x i       | MR i     | RC i     | RC glyph[star] i   |
|---------|-----------|----------|----------|--------------------|
| 1       | 154 . 07% | 7 . 75%  | 11 . 94% | 25 . 00%           |
| 2       | 102 . 72% | 11 . 63% | 11 . 94% | 25 . 00%           |
| 3       | 85 . 97%  | 13 . 89% | 11 . 94% | 25 . 00%           |
| 4       | 73 . 50%  | 16 . 25% | 11 . 94% | 25 . 00%           |
| σ ( x ) |           |          | 47 . 78% |                    |

<!-- formula-not-decoded -->

As previously, λ i = 0 because x i &gt; 0 and we obtain:

<!-- formula-not-decoded -->

The solution of the second optimization problem is then a nonnormalized ERC portfolio because ∑ n i =1 x i is not necessarily equal to 1. If we note c erc = ∑ n i =1 ln ( x erc ) i , we deduce that:

<!-- formula-not-decoded -->

Let x glyph[star] ( c ) be the portfolio defined by:

<!-- formula-not-decoded -->

We have x glyph[star] ( c ) &gt; 0 ,

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

We conclude that x glyph[star] ( c ) is the solution of the optimization problem. x glyph[star] ( c ) is then a leveraged ERC portfolio if c &gt; c erc and a deleveraged ERC portfolio if c &lt; c erc . In our example, c erc is equal to -5 . 7046. If c = -10, we have:

<!-- formula-not-decoded -->

We verify that the solution of Question 2(b) is such that ∑ n i =1 x i = 34 . 17% and RC glyph[star] i = RC glyph[star] j . If c = 0, we obtain:

<!-- formula-not-decoded -->

In this case, the solution is a leveraged ERC portfolio.

- (e) From the previous question, we know that the ERC optimization portfolio is the solution of the second optimization problem if we use c erc for the control variable. In this case, we have ∑ n i =1 x glyph[star] i ( c erc ) = 1 meaning that x erc is also the solution of the first optimization problem. We deduce that λ 0 = 0 if c = c erc . The first optimization problem is a convex problem with a convex inequality constraint. The objective function is then an increasing function of the control variable c :

<!-- formula-not-decoded -->

We have seen that the minimum variance portfolio corresponds to c = -∞ , that the EW portfolio is obtained with c = -n ln n and that the ERC portfolio is the solution of the optimization problem when c is equal to c erc . Moreover, we have -∞ ≤ c erc ≤ -n ln n . We deduce that the volatility of the ERC portfolio is between the volatility of the long-only minimum variance portfolio and the volatility of the equally weighted portfolio:

<!-- formula-not-decoded -->

## 2.9 Risk parity portfolios with skewness and kurtosis

1. (a) We use the formulas given in TR-RPB on page 94. The mean µ corresponds to M 1 :

<!-- formula-not-decoded -->

Let µ r be the centered r -order moment. We have σ = √ µ 2 , γ 1 = µ 3 /µ 3 / 2 2 and γ 2 = µ 4 /µ 2 2 -3. The difficulty is to read the good value of µ ( i ) r for the asset i from the matrices M 2 , M 3 and M 4 . We have µ ( i ) r = ( M r ) i,j where the index j is given by the following table:

<!-- formula-not-decoded -->

The volatility is then:

<!-- formula-not-decoded -->

For the skewness, we obtain:

<!-- formula-not-decoded -->

whereas the excess kurtosis is:

<!-- formula-not-decoded -->

- (b) Let x be the portfolio. We know that (TR-RPB, page 94):

<!-- formula-not-decoded -->

We obtain µ 1 (Π) = 13 . 732 × 10 -4 , µ 2 (Π) = 2 . 706 × 10 -4 , µ 3 (Π) = -1 . 117 × 10 -6 and µ 4 (Π) = 0 . 252 × 10 -6 .

- (c) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- (d) The risk allocation of the EW portfolio is:
- (e) If we consider the Cornish-Fisher value-at-risk, we get:
2. (a) We obtain the following results:
- (b) If we consider the Cornish-Fisher value-at-risk, the results become:

| Asset       | x i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 33 . 333% | 3 . 719% | 1 . 240% | 48 . 272%          |
| 2           | 33 . 333% | 0 . 372% | 0 . 124% | 4 . 825%           |
| 3           | 33 . 333% | 3 . 614% | 1 . 205% | 46 . 903%          |
| VaR α ( x ) | 2 . 568%  | 2 . 568% | 2 . 568% | 2 . 568%           |

| Asset       | x i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 33 . 333% | 3 . 919% | 1 . 306% | 48 . 938%          |
| 2           | 33 . 333% | 0 . 319% | 0 . 106% | 3 . 977%           |
| 3           | 33 . 333% | 3 . 770% | 1 . 257% | 47 . 085%          |
| VaR α ( x ) | 2 . 669%  | 2 . 669% | 2 . 669% | 2 . 669%           |

| Asset       | x i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 17 . 371% | 3 . 151% | 0 . 547% | 33 . 333%          |
| 2           | 65 . 208% | 0 . 840% | 0 . 547% | 33 . 333%          |
| 3           | 17 . 421% | 3 . 142% | 0 . 547% | 33 . 333%          |
| VaR α ( x ) | 1 . 642%  | 1 . 642% | 1 . 642% | 1 . 642%           |

| Asset       | x i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 17 . 139% | 3 . 253% | 0 . 558% | 33 . 333%          |
| 2           | 65 . 659% | 0 . 849% | 0 . 558% | 33 . 333%          |
| 3           | 17 . 202% | 3 . 241% | 0 . 558% | 33 . 333%          |
| VaR α ( x ) | 1 . 673%  | 1 . 673% | 1 . 673% | 1 . 673%           |

We notice that the weights of the portfolio are very close to the weights obtained with the Gaussian value-at-risk. The impact of the skewness and kurtosis is thus limited.

## Introduction to Risk Parity and Budgeting

- (c) If α is equal to 99%, the ERC portfolio with the Gaussian valueat-risk is:

| Asset       | x i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 17 . 403% | 4 . 559% | 0 . 793% | 33 . 333%          |
| 2           | 64 . 950% | 1 . 222% | 0 . 793% | 33 . 333%          |
| 3           | 17 . 647% | 4 . 497% | 0 . 793% | 33 . 333%          |
| VaR α ( x ) | 2 . 380%  | 2 . 380% | 2 . 380% | 2 . 380%           |

whereas the ERC portfolio with the Cornish-Fisher value-at-risk is:

| Asset       | x i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 16 . 467% | 4 . 770% | 0 . 785% | 33 . 333%          |
| 2           | 67 . 860% | 1 . 157% | 0 . 785% | 33 . 333%          |
| 3           | 15 . 672% | 5 . 012% | 0 . 785% | 33 . 333%          |
| VaR α ( x ) | 2 . 356%  | 2 . 356% | 2 . 356% | 2 . 356%           |

The impact is higher. In particular, we see that the weight of bonds increases if we take into account skewness and kurtosis.

## Chapter 3

## Exercises related to risk parity applications

## 3.1 Computation of heuristic portfolios

1. All the results are expressed in %.
2. (a) To compute the unconstrained tangency portfolio, we use the analytical formula (TR-RPB, page 14):

<!-- formula-not-decoded -->

We obtain the following results:

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 11 . 11% | 6 . 56%  | 0 . 73% | 5 . 96%            |
|       2 | 17 . 98% | 13 . 12% | 2 . 36% | 19 . 27%           |
|       3 | 2 . 55%  | 6 . 56%  | 0 . 17% | 1 . 37%            |
|       4 | 33 . 96% | 9 . 84%  | 3 . 34% | 27 . 31%           |
|       5 | 34 . 40% | 16 . 40% | 5 . 64% | 46 . 09%           |

- (b) We obtain the following results for the equally weighted portfolio:
- (c) For the minimum variance portfolio, we have:

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 20 . 00% | 7 . 47%  | 1 . 49% | 13 . 43%           |
|       2 | 20 . 00% | 15 . 83% | 3 . 17% | 28 . 48%           |
|       3 | 20 . 00% | 9 . 98%  | 2 . 00% | 17 . 96%           |
|       4 | 20 . 00% | 9 . 89%  | 1 . 98% | 17 . 80%           |
|       5 | 20 . 00% | 12 . 41% | 2 . 48% | 22 . 33%           |

|   Asset | x i        | MR i    | RC i      | RC glyph[star] i   |
|---------|------------|---------|-----------|--------------------|
|       1 | 74 . 80%   | 9 . 08% | 6 . 79%   | 74 . 80%           |
|       2 | - 15 . 04% | 9 . 08% | - 1 . 37% | - 15 . 04%         |
|       3 | 21 . 63%   | 9 . 08% | 1 . 96%   | 21 . 63%           |
|       4 | 10 . 24%   | 9 . 08% | 0 . 93%   | 10 . 24%           |
|       5 | 8 . 36%    | 9 . 08% | 0 . 76%   | 8 . 36%            |

- (d) For the most diversified portfolio, we have:
- (e) For the ERC portfolio, we have:
- (f) We recall the definition of the statistics:

|   Asset | x i        | MR i     | RC i      | RC glyph[star] i   |
|---------|------------|----------|-----------|--------------------|
|       1 | - 14 . 47% | 4 . 88%  | - 0 . 71% | - 5 . 34%          |
|       2 | 4 . 83%    | 9 . 75%  | 0 . 47%   | 3 . 56%            |
|       3 | 18 . 94%   | 7 . 31%  | 1 . 38%   | 10 . 47%           |
|       4 | 49 . 07%   | 12 . 19% | 5 . 98%   | 45 . 24%           |
|       5 | 41 . 63%   | 14 . 63% | 6 . 09%   | 46 . 06%           |

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 27 . 20% | 7 . 78%  | 2 . 12% | 20 . 00            |
|       2 | 13 . 95% | 15 . 16% | 2 . 12% | 20 . 00            |
|       3 | 20 . 86% | 10 . 14% | 2 . 12% | 20 . 00            |
|       4 | 19 . 83% | 10 . 67% | 2 . 12% | 20 . 00            |
|       5 | 18 . 16% | 11 . 65% | 2 . 12% | 20 . 00            |

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We obtain the following results:

| Statistic   | x glyph[star]   | x ew     | x mv     | x mdp     | x erc    |
|-------------|-----------------|----------|----------|-----------|----------|
| µ ( x )     | 9 . 46%         | 8 . 40%  | 6 . 11%  | 9 . 67%   | 8 . 04%  |
| σ ( x )     | 12 . 24%        | 11 . 12% | 9 . 08%  | 13 . 22%  | 10 . 58% |
| SR( x | r ) | 60 . 96%        | 57 . 57% | 45 . 21% | 58 . 03%  | 57 . 15% |
| σ ( x | b ) | 0 . 00%         | 4 . 05%  | 8 . 21%  | 4 . 06%   | 4 . 35%  |
| β ( x | b ) | 100 . 00%       | 85 . 77% | 55 . 01% | 102 . 82% | 81 . 00% |
| ρ ( x | b ) | 100 . 00%       | 94 . 44% | 74 . 17% | 95 . 19%  | 93 . 76% |

We notice that all the portfolios present similar performance in terms of Sharpe Ratio. The minimum variance portfolio shows the smallest Sharpe ratio, but it also shows the lowest correlation with the tangency portfolio.

2. The tangency portfolio, the equally weighted portfolio and the ERC portfolio are already long-only. For the minimum variance portfolio, we obtain:

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 65 . 85% | 9 . 37%  | 6 . 17% | 65 . 85%           |
|       2 | 0 . 00%  | 13 . 11% | 0 . 00% | 0 . 00%            |
|       3 | 16 . 72% | 9 . 37%  | 1 . 57% | 16 . 72%           |
|       4 | 9 . 12%  | 9 . 37%  | 0 . 85% | 9 . 12%            |
|       5 | 8 . 32%  | 9 . 37%  | 0 . 78% | 8 . 32%            |

whereas we have for the most diversified portfolio:

|   Asset | x i      | MR i     | RC i    | RC glyph[star] i   |
|---------|----------|----------|---------|--------------------|
|       1 | 0 . 00%  | 5 . 50%  | 0 . 00% | 0 . 00%            |
|       2 | 1 . 58%  | 9 . 78%  | 0 . 15% | 1 . 26%            |
|       3 | 16 . 81% | 7 . 34%  | 1 . 23% | 10 . 04%           |
|       4 | 44 . 13% | 12 . 23% | 5 . 40% | 43 . 93%           |
|       5 | 37 . 48% | 14 . 68% | 5 . 50% | 44 . 77%           |

The results become:

| Statistic   | x glyph[star]   | x ew     | x mv     | x mdp    | x erc    |
|-------------|-----------------|----------|----------|----------|----------|
| µ ( x )     | 9 . 46%         | 8 . 40%  | 6 . 68%  | 9 . 19%  | 8 . 04%  |
| σ ( x )     | 12 . 24%        | 11 . 12% | 9 . 37%  | 12 . 29% | 10 . 58% |
| SR( x | r ) | 60 . 96%        | 57 . 57% | 49 . 99% | 58 . 56% | 57 . 15% |
| σ ( x | b ) | 0 . 00%         | 4 . 05%  | 7 . 04%  | 3 . 44%  | 4 . 35%  |
| β ( x | b ) | 100 . 00%       | 85 . 77% | 62 . 74% | 96 . 41% | 81 . 00% |
| ρ ( x | b ) | 100 . 00%       | 94 . 44% | 82 . 00% | 96 . 06% | 93 . 76% |

## 3.2 Equally weighted portfolio

1. (a) The elements of the covariance matrix are Σ i,j = ρ i,j σ i σ j . If we consider a portfolio x = ( x 1 , . . . , x n ), its volatility is:

<!-- formula-not-decoded -->

For the equally weighted portfolio, we have x i = n -1 and:

<!-- formula-not-decoded -->

100

(b) We have:

and:

<!-- formula-not-decoded -->

(c) If σ i = σ j = σ , we obtain:

<!-- formula-not-decoded -->

Let ¯ ρ be the mean correlation. We have:

<!-- formula-not-decoded -->

We deduce that:

We finally obtain:

<!-- formula-not-decoded -->

When ¯ ρ is equal to zero, the volatility σ ( x ) is equal to σ/ √ n . When the number of assets tends to + ∞ , it follows that:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

## (d) If ρ i,j = ρ , we obtain:

<!-- formula-not-decoded -->

We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

and:

It follows that:

<!-- formula-not-decoded -->

When the correlation is uniform, the variance σ 2 ( x ) is the weighted average between σ 2 0 ( x ) and σ 2 1 ( x ).

## 2. (a) The risk contributions are equal to:

<!-- formula-not-decoded -->

In the case of the EW portfolio, we obtain:

glyph[negationslash]

<!-- formula-not-decoded -->

- (b) If asset returns are independent, we have:

<!-- formula-not-decoded -->

101

In the case of perfect correlation, we obtain:

glyph[negationslash]

<!-- formula-not-decoded -->

(c) If σ i = σ j = σ , we obtain:

glyph[negationslash]

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

We deduce that the risk contributions are proportional to the ratio between the mean correlation of asset i and the mean correlation of the asset universe.

## (d) We recall that we have:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

We then obtain:

<!-- formula-not-decoded -->

We verify that the risk contribution RC i is a weighted average of RC glyph[star] 0 ,i and RC glyph[star] 1 ,i .

3. (a) We have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (b) The risk contributions are equal to:

<!-- formula-not-decoded -->

In the case of the EW portfolio, we obtain:

<!-- formula-not-decoded -->

- (c) When the number of assets is large and β i &gt; 0, we obtain:

<!-- formula-not-decoded -->

because ¯ β &gt; 0. We deduce that the risk contributions are approximately proportional to the beta coefficients:

<!-- formula-not-decoded -->

In Figure 3.1, we compare the exact and approximated values of RC glyph[star] i . For that, we simulate β i and ˜ σ i with β i ∼ U [0 . 5 , 1 . 5] and ˜ σ i ∼ U [0 , 20%] whereas σ m is set to 25%. We notice that the approximated value is very close to the exact value when n increases.

## 3.3 Minimum variance portfolio

1. (a) The optimization program is:

<!-- formula-not-decoded -->

FIGURE 3.1 : Comparing the exact and approximated values of RC glyph[star] i

<!-- image -->

We can show that the optimal portfolio is then equal to (TR-RPB, page 11):

<!-- formula-not-decoded -->

Let C = C n ( ρ ) be the constant correlation matrix. We have Σ = σσ glyph[latticetop] ◦ C and Σ -1 = Γ ◦ C -1 with Γ i,j = ( σ i σ j ) -1 . The computation of C -1 gives 1 :

<!-- formula-not-decoded -->

Because tr ( AB ) = tr ( BA ), we obtain:

<!-- formula-not-decoded -->

glyph[negationslash]

if i = j and:

<!-- formula-not-decoded -->

1 We use the relationship:

<!-- formula-not-decoded -->

It follows that:

glyph[negationslash]

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (b) When ρ = 1, we obtain:

<!-- formula-not-decoded -->

where H is the harmonic mean:

<!-- formula-not-decoded -->

The weights are all positive if the sign of σ i -H is the same for all the assets. By definition of the harmonic mean, the only solution is when the volatilities are the same for all the assets.

- (c) When ρ = 0, we obtain x glyph[star] i ∝ -σ -2 i . Because 1 glyph[latticetop] x glyph[star] = 1, the solution is:

<!-- formula-not-decoded -->

The weight of asset i is inversely proportional to its variance.

106

- (d) We have:

<!-- formula-not-decoded -->

Let P A ( λ ) be the characteristic polynomial of A . It follows that:

<!-- formula-not-decoded -->

A necessary condition for C to be definite positive is that the determinant is positive:

<!-- formula-not-decoded -->

The lower bound is then ρ -= -( n -1) -1 . In this case, we obtain:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

When ρ = ρ -, the MV portfolio coincides with the ERC portfolio.

- (e) We have

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

with:

If ρ -≤ ρ ≤ 0, we have a i ≤ 0 and b i ≥ 0. We would like to show that x glyph[star] i or equivalently a i + b i is positive. We then have to show that:

<!-- formula-not-decoded -->

for every asset. If σ i ≥ H , this inequality is satisfied. If σ i &lt; H , it means that:

<!-- formula-not-decoded -->

If ρ -≤ ρ ≤ 0, we conclude that x glyph[star] i ≥ 0. Moreover, we know that if ρ = 1, at least one asset has a negative weight. It implies that there exists a correlation ρ glyph[star] &gt; 0 such that the weights are all positive if ρ ≤ ρ glyph[star] . It is obvious that ρ glyph[star] must satisfy this equation:

<!-- formula-not-decoded -->

for one asset. We finally obtain:

<!-- formula-not-decoded -->

with σ + = sup σ i .

- (f) We have reported the relationship between inf x glyph[star] i and ρ in Figure 3.2. We notice that inf x glyph[star] i is close to one for the second set of parameters (i.e. when the dispersion across σ i is high) and inf x glyph[star] i is close to zero for the third set of parameters (i.e. when the dispersion across σ i is low). We may then postulate these two rules 2 :

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

2 If you are interested to prove these two rules, you have to use the following inequality:

<!-- formula-not-decoded -->

where A ( σ i ) and H ( σ i ) are the arithmetic and harmonic means of { σ 1 , . . . , σ n } .

FIGURE 3.2 : Relationship between ρ and inf x glyph[star] i

<!-- image -->

- (g) For the first set of parameters, ρ glyph[star] is equal to 29 . 27% and the optimal weights are:

| ρ               | ρ -      | 0        | ρ glyph[star]   | 0 . 9      | 1          |
|-----------------|----------|----------|-----------------|------------|------------|
| x glyph[star] 1 | 38 . 96% | 53 . 92% | 72 . 48%        | 149 . 07%  | 172 . 69%  |
| x glyph[star] 2 | 25 . 97% | 23 . 97% | 21 . 48%        | 11 . 20%   | 8 . 03%    |
| x glyph[star] 3 | 19 . 48% | 13 . 48% | 6 . 04%         | - 24 . 67% | - 34 . 14% |
| x glyph[star] 4 | 15 . 58% | 8 . 63%  | 0 . 00%         | - 35 . 61% | - 46 . 59% |

For the second set of parameters, ρ glyph[star] is equal to 71 . 15% and the optimal weights are:

| ρ               | ρ -      | 0        | ρ glyph[star]   | 0 . 9      | 1           |
|-----------------|----------|----------|-----------------|------------|-------------|
| x glyph[star] 1 | 21 . 42% | 22 . 89% | 40 . 38%        | 82 . 16%   | 621 . 36%   |
| x glyph[star] 2 | 20 . 35% | 20 . 65% | 24 . 30%        | 33 . 00%   | 145 . 26%   |
| x glyph[star] 3 | 19 . 38% | 18 . 73% | 11 . 02%        | - 7 . 40%  | - 245 . 13% |
| x glyph[star] 4 | 18 . 50% | 17 . 07% | 0 . 00%         | - 40 . 75% | - 566 . 75% |
| x glyph[star] 5 | 20 . 35% | 20 . 65% | 24 . 30%        | 33 . 00%   | 145 . 26%   |

For the third set of parameters, ρ glyph[star] is equal to 1 . 77% and the optimal

weights are:

| ρ                        | ρ -      | 0        | ρ glyph[star]   | 0 . 9     | 1         |
|--------------------------|----------|----------|-----------------|-----------|-----------|
| x glyph[star] 1 81 . 41% | 98 . 56% | 98 . 98% | 104 . 07%       | 104 . 21% |           |
| x glyph[star] 2 8 . 14%  | 0 . 99%  | 0 . 81%  | - 1 . 32%       | - 1 . 37% |           |
| x glyph[star] 3 4 . 07%  | 0 . 25%  | 0 . 15%  | - 0 .           | 98%       | - 1 . 01% |
| x glyph[star] 4 2 . 71%  | 0 . 11%  | 0        | . 04%           | - 0 . 73% | - 0 . 75% |
| x glyph[star] 5          | 2 . 04%  | 0 . 06%  | 0 . 01%         | - 0 . 57% | - 0 . 59% |
| x glyph[star] 6          | 1 . 63%  | 0 . 04%  | 0 . 00%         | - 0 . 47% | - 0 . 48% |

## 2. (a) We have:

<!-- formula-not-decoded -->

The Sherman-Morrison-Woodbury formula is (TR-RPB, page 167):

<!-- formula-not-decoded -->

where u and v are two vectors and A is an invertible square matrix. By setting A = D and u = v = σ m β , we obtain:

<!-- formula-not-decoded -->

We note ˜ β i = β i / ˜ σ 2 i and κ = ˜ β glyph[latticetop] β . We have ˜ β = D -1 β and:

<!-- formula-not-decoded -->

- (b) The analytical expression of the minimum variance portfolio is:

<!-- formula-not-decoded -->

We have:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

110

- (c) We have:

with:

<!-- formula-not-decoded -->

- (d) The optimal weight x glyph[star] i is positive if:

<!-- formula-not-decoded -->

or equivalently:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

If β i = β j = β , we obtain:

<!-- formula-not-decoded -->

We deduce that the weights are positive for all the assets if the betas are the same. If ˜ σ i = ˜ σ j = ˜ σ , we have:

<!-- formula-not-decoded -->

The weights are all positive if and only if:

<!-- formula-not-decoded -->

If ˜ σ glyph[greatermuch] σ m , the previous inequality holds. Except in this case, the inequality cannot be verified, i.e. the weights cannot be all positive.

- (e) We obtain the following results:

| σ m             | 5 . 00%   | 10 . 00%   | 15 . 00%      | 20 . 00%   | 25 . 00%    |
|-----------------|-----------|------------|---------------|------------|-------------|
| x glyph[star] 1 | 49 . 41%  | 90 . 71%   | 125 . 69% 149 | . 41%      | 164 . 78%   |
| x glyph[star] 2 | 10 . 26%  | 16 . 52%   | 21 . 83%      | 25 . 43%   | 27 . 76%    |
| x glyph[star] 3 | 8 . 16%   | 10 . 37%   | 12 . 24%      | 13 . 50%   | 14 . 32%    |
| x glyph[star] 4 | 24 . 24%  | 16 . 84%   | 10 . 57%      | 6 . 31%    | 3 . 56%     |
| x glyph[star] 5 | 7 . 46%   | - 32 . 41% | - 66 . 18%    | - 89 . 08% | - 103 . 93% |
| x glyph[star] 6 | 0 . 47%   | - 2 . 03%  | - 4 . 14%     | - 5 . 57%  | - 6 . 50%   |
| β glyph[star]   | 1 . 29    | 1 . 07     | 1 . 03        | 1 . 01     | 1 . 01      |

## 3.4 Most diversified portfolio

1. (a) Let R ( x ) be the risk measure of the portfolio x . We note R i = R ( e i ) the risk associated to the i th asset. The diversification ratio is the ratio between the weighted mean of the individual risks and the portfolio risk (TR-RPB, page 168):

<!-- formula-not-decoded -->

If we assume that the risk measure satisfies the Euler allocation principle, we have:

<!-- formula-not-decoded -->

- (b) If R ( x ) satisfies the Euler allocation principle, we know that R i ≥ MR i (TR-RPB, page 78). We deduce that:

<!-- formula-not-decoded -->

Let x mr be the portfolio that minimizes the risk measure. We have:

<!-- formula-not-decoded -->

- (c) If we consider the volatility risk measure, the minimum risk portfolio is the minimum variance portfolio. We have (TR-RPB, page 164):

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

- (d) The MDP is the portfolio which maximizes the diversification ratio when the risk measure is the volatility (TR-RPB, page 168). We have:

<!-- formula-not-decoded -->

If we consider that the risk premium π i = µ i -r of the asset i is proportional to its volatility σ i , we obtain:

<!-- formula-not-decoded -->

where s is the coefficient of proportionality. Maximizing the diversification ratio is equivalent to maximizing the Sharpe ratio. We recall that the expression of the tangency portfolio is:

<!-- formula-not-decoded -->

We deduce that the weights of the MDP are:

<!-- formula-not-decoded -->

The volatility of the MDP is then:

<!-- formula-not-decoded -->

- (e) We have seen in Exercise 1.11 that another expression of the unconstrained tangency portfolio is:

<!-- formula-not-decoded -->

We deduce that the MDP is also:

<!-- formula-not-decoded -->

where ¯ σ ( x glyph[star] ) = x glyph[star] glyph[latticetop] σ . Nevertheless, this solution is endogenous.

## 2. (a) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We deduce that:

and:

<!-- formula-not-decoded -->

## (b) We know that (TR-RPB, page 167):

<!-- formula-not-decoded -->

where ˜ β i = β i / ˜ σ 2 i . We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

Using Equations (3.1) and (3.2), ρ glyph[star] is defined as follows:

<!-- formula-not-decoded -->

- (c) The optimal weight x glyph[star] i is positive if:

<!-- formula-not-decoded -->

or equivalently:

- (d) We recall that:

<!-- formula-not-decoded -->

If β i &lt; 0, an increase of the idiosyncratic volatility ˜ σ i increases ρ i,m and decreases the ratio σ i / ˜ σ 2 i . We deduce that the weight is a decreasing function of the specific volatility ˜ σ i . If β i &gt; 0, an increase of the idiosyncratic volatility ˜ σ i decreases ρ i,m and decreases the ratio σ i / ˜ σ 2 i . We cannot conclude in this case.

3. (a) The MDP coincide with the MV portfolio when the volatility is the same for all the assets.
2. (b) The formula cannot be used directly, because it depends on σ ( x glyph[star] ) and DR ( x glyph[star] ). However, we notice that:

<!-- formula-not-decoded -->

It suffices then to rescale these weights to obtain the solution. Using the numerical values of the parameters, ρ glyph[star] = 98 . 92% and we obtain the following results:

|                     | β i    | ρ i,m    | x i ∈ R    | x i ∈ R    | x i ≥ 0   | x i ≥ 0   |
|---------------------|--------|----------|------------|------------|-----------|-----------|
|                     | β i    | ρ i,m    | MDP        | MV         | MDP       | MV        |
| x glyph[star] 1     | 0 . 80 | 99 . 23% | - 27 . 94% | 211 . 18%  | 0 . 00%   | 100 . 00% |
| x glyph[star] 2     | 0 . 90 | 96 . 35% | 43 . 69%   | - 51 . 98% | 25 . 00%  | 0 . 00%   |
| x glyph[star] 3     | 1 . 10 | 82 . 62% | 43 . 86%   | - 24 . 84% | 39 . 24%  | 0 . 00%   |
| x glyph[star] 4     | 1 . 20 | 84 . 80% | 40 . 39%   | - 34 . 37% | 35 . 76%  | 0 . 00%   |
| σ ( x glyph[star] ) |        |          | 24 . 54%   | 13 . 42%   | 23 . 16%  | 16 . 12%  |

<!-- formula-not-decoded -->

- (c) The results are:
- (d) These two examples show that the MDP may have a different behavior than the minimum variance portfolio. Contrary to the latter, the most diversified portfolio is not necessarily a low-beta or a lowvolatility portfolio.

|                     | x i ∈ R    | x i ∈ R    | x i ≥ 0   | x i ≥ 0   |
|---------------------|------------|------------|-----------|-----------|
|                     | MDP        | MV         | MDP       | MV        |
| x glyph[star] 1     | - 36 . 98% | 60 . 76%   | 0 . 00%   | 48 . 17%  |
| x glyph[star] 2     | - 36 . 98% | 60 . 76%   | 0 . 00%   | 48 . 17%  |
| x glyph[star] 3     | 91 . 72%   | - 18 . 54% | 50 . 00%  | 0 . 00%   |
| x glyph[star] 4     | 82 . 25%   | - 2 . 98%  | 50 . 00%  | 3 . 66%   |
| σ ( x glyph[star] ) | 48 . 59%   | 6 . 43%    | 30 . 62%  | 9 . 57%   |

## 3.5 Risk allocation with yield curve factors

1. (a) Let v i be the i th eigenvector. We have:

<!-- formula-not-decoded -->

Generally, we assume that the eigenvector is normalized, that is v glyph[latticetop] i v i = 1. In a matrix form, the previous relationship becomes:

<!-- formula-not-decoded -->

with Λ = diag ( λ 1 , . . . , λ n ) and V = ( v 1 · · · v n ) . We deduce that:

<!-- formula-not-decoded -->

We have:

<!-- formula-not-decoded -->

116

and 3 :

<!-- formula-not-decoded -->

(b) We have Σ v i = λ i v i or v glyph[latticetop] i Σ = λ i v glyph[latticetop] i . We deduce that:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

Moreover, we have:

<!-- formula-not-decoded -->

We finally obtain λ i v glyph[latticetop] i v j = λ j v glyph[latticetop] i v j or:

<!-- formula-not-decoded -->

glyph[negationslash]

Because λ i = λ j , we conclude that v glyph[latticetop] i v j meaning that eigenvectors are orthogonal. We then have V glyph[latticetop] V = I and:

<!-- formula-not-decoded -->

(c) If C = C n ( ρ ), we know that λ 2 = . . . = λ n = λ . It follows that:

<!-- formula-not-decoded -->

and 4 :

<!-- formula-not-decoded -->

We deduce that:

and:

<!-- formula-not-decoded -->

3 Because det ( V ) · det ( V -1 ) = det ( I ) = 1.

4 See Exercise 3.2.

<!-- formula-not-decoded -->

It proves the result because ¯ ρ = ρ . We note π 1 the percentage of variance explained by the first eigenvalue. We have:

<!-- formula-not-decoded -->

We get π 1 ≥ π -1 with:

<!-- formula-not-decoded -->

π -1 takes the following values:

|   n/ ¯ ρ | 10%     | 20%     | 50%     | 70%     | 90%     |
|----------|---------|---------|---------|---------|---------|
|        2 | 55 . 0% | 60 . 0% | 75 . 0% | 85 . 0% | 95 . 0% |
|        3 | 40 . 0% | 46 . 7% | 66 . 7% | 80 . 0% | 93 . 3% |
|        5 | 28 . 0% | 36 . 0% | 60 . 0% | 76 . 0% | 92 . 0% |
|       10 | 19 . 0% | 28 . 0% | 55 . 0% | 73 . 0% | 91 . 0% |

We notice that π -1 glyph[similarequal] ¯ ρ when n is large.

- (d) We obtain the following results:

| Asset   | v 1      | v 2        | v 3        | v 4        |
|---------|----------|------------|------------|------------|
| 1       | 0 . 2704 | 0 . 5900   | 0 . 3351   | 0 . 6830   |
| 2       | 0 . 4913 | 0 . 3556   | 0 . 3899   | - 0 . 6929 |
| 3       | 0 . 4736 | 0 . 2629   | - 0 . 8406 | - 0 . 0022 |
| 4       | 0 . 6791 | - 0 . 6756 | 0 . 1707   | 0 . 2309   |
| λ i     | 0 . 0903 | 0 . 0416   | 0 . 0358   | 0 . 0156   |

Let us consider the following optimization problem:

<!-- formula-not-decoded -->

The first-order condition is Σ x -λx = 0 where λ is the Lagrange coefficient associated to the normalization constraint x glyph[latticetop] x = 1. It corresponds precisely to the definition of the eigendecomposition. We deduce that x glyph[star] is the first eigenvector:

<!-- formula-not-decoded -->

It means that the first eigenvector is the maximum variance portfolio under the normalization constraint. In the same way, we can

show that the last eigenvector is the minimum variance portfolio under the normalization constraint:

<!-- formula-not-decoded -->

- (e) In the case of the correlation matrix, the eigendecomposition is:

| Asset   | v 1      | v 2        | v 3        | v 4        |
|---------|----------|------------|------------|------------|
| 1       | 0 . 4742 | 0 . 6814   | 0 . 0839   | - 0 . 5512 |
| 2       | 0 . 6026 | 0 . 2007   | - 0 . 2617 | 0 . 7267   |
| 3       | 0 . 4486 | - 0 . 3906 | 0 . 8035   | 0 . 0253   |
| 4       | 0 . 4591 | - 0 . 5855 | - 0 . 5281 | - 0 . 4092 |
| λ i     | 1 . 9215 | 0 . 9467   | 0 . 7260   | 0 . 4059   |

We obtain π 1 = 48 . 04% and π -1 = 47 . 50% because ¯ ρ = 30%. We notice that the lower bound is close to the true value.

- (f) Let us specify the risk model as follows (TR-RPB, page 38):

<!-- formula-not-decoded -->

where R t is the vector of asset returns, F t is the vector of risk factors and ε t is the vector of idiosyncratic factors. We assume that cov ( R t ) = Σ, cov ( F t ) = Ω and cov( ε t ) = D . Moreover, we suppose that the risk factors and the idiosyncratic factors are independent. We know that (TR-RPB, page 38):

<!-- formula-not-decoded -->

If we consider a principal component analysis, we have (TR-RPB, page 216):

<!-- formula-not-decoded -->

We could then consider that the risk factors correspond to the eigenfactors and we have A = V , Ω = Λ and D = 0 . In the case of two factors, the risk factors are the first two eigenfactors and we have A = ( v 1 v 2 ) , Ω = diag ( λ 1 , λ 2 ) and D = Σ -A Ω A glyph[latticetop] . We notice that:

<!-- image -->

Another expression of D is then D = B Φ B glyph[latticetop] with B = ( v 3 v 4 ) and Φ = diag ( λ 3 , λ 4 ). We also verify that cov ( F t , ε t ) = 0 by definition of the eigendecomposition. If we would like to impose that D is diagonal, a simple way is to consider only the diagonal elements of the matrix Σ -A Ω A glyph[latticetop] . We have:

<!-- formula-not-decoded -->

The first factor is a long-only portfolio. It represents the market factor. The second factor is a long-short portfolio. It represents an arbitrage factor between the first two assets and the last two assets.

2. (a) We consider that the risk factors are the zero-coupon rates. For each maturity, we compute the sensitivity (TR-RPB, page 204):

<!-- formula-not-decoded -->

where D t ( T i ), B t ( T i ) and C ( T i ) are the duration, the price and the coupon of the zero-coupon bond with maturity T i . Using Equation (4.2) of TR-RPB on page 204, we obtain the following results:

| T i         | δ ( T i )   | MR i      | RC i     | RC glyph[star] i   |
|-------------|-------------|-----------|----------|--------------------|
| 1Y          | - 1 . 00    | - 0 . 21% | 0 . 21%  | 1 . 98%            |
| 3Y          | - 2 . 94    | - 0 . 41% | 1 . 20%  | 11 . 20%           |
| 5Y          | - 4 . 77    | - 0 . 47% | 2 . 25%  | 21 . 07%           |
| 7Y          | - 6 . 37    | - 0 . 48% | 3 . 08%  | 28 . 75%           |
| 10Y         | - 8 . 36    | - 0 . 47% | 3 . 96%  | 37 . 01%           |
| VaR α ( x ) | 10 . 70%    | 10 . 70%  | 10 . 70% | 10 . 70%           |

If we prefer to consider the number n i of the zero-coupon bond with maturity T i , we have:

Finally, if we measure the exposures in terms of relative weights,

| T i         | n i      | MR i     | RC i     | RC glyph[star] i   |
|-------------|----------|----------|----------|--------------------|
| 1Y          | 1 . 00   | 0 . 21%  | 0 . 21%  | 1 . 98%            |
| 3Y          | 1 . 00   | 1 . 20%  | 1 . 20%  | 11 . 20%           |
| 5Y          | 1 . 00   | 2 . 25%  | 2 . 25%  | 21 . 07%           |
| 7Y          | 1 . 00   | 3 . 08%  | 3 . 08%  | 28 . 75%           |
| 10Y         | 1 . 00   | 3 . 96%  | 3 . 96%  | 37 . 01%           |
| VaR α ( x ) | 10 . 70% | 10 . 70% | 10 . 70% | 10 . 70%           |

we obtain (TR-RPB, Equation (4.3), page 205):

| T i                  | glyph[pi1] i         | MR i                 | RC i                 | RC glyph[star] i     |
|----------------------|----------------------|----------------------|----------------------|----------------------|
| 1Y                   | 21 . 28%             | 1 . 00%              | 0 . 21%              | 1 . 98%              |
| 3Y                   | 20 . 99%             | 5 . 71%              | 1 . 20%              | 11 . 20%             |
| 5Y                   | 20 . 39%             | 11 . 06%             | 2 . 25%              | 21 . 07%             |
| 7Y                   | 19 . 46%             | 15 . 81%             | 3 . 08%              | 28 . 75%             |
| 10Y                  | 17 . 88%             | 22 . 16%             | 3 . 96%              | 37 . 01%             |
| VaR α ( x ) 10 . 70% | VaR α ( x ) 10 . 70% | VaR α ( x ) 10 . 70% | VaR α ( x ) 10 . 70% | VaR α ( x ) 10 . 70% |

## (b) The eigendecomposition of Σ is:

| T i                    | v 1       | v 2        | v 3        | v 4        | v 5        |
|------------------------|-----------|------------|------------|------------|------------|
| 1Y                     | 0 . 2475  | - 0 . 7909 | - 0 . 5471 | 0 . 1181   | 0 . 0016   |
| 3Y                     | 0 . 4427  | - 0 . 3469 | 0 . 5747   | - 0 . 5898 | 0 . 0739   |
| 5Y                     | 0 . 5012  | 0 . 0209   | 0 . 3292   | 0 . 6215   | - 0 . 5038 |
| 7Y                     | 0 . 5040  | 0 . 2487   | - 0 . 0736 | 0 . 2583   | 0 . 7823   |
| 10Y                    | 0 . 4874  | 0 . 4380   | - 0 . 5066 | - 0 . 4304 | - 0 . 3588 |
| λ i ( × 10 - 6 )       | 16 . 6446 | 1 . 5685   | 0 . 2421   | 0 . 0273   | 0 . 0045   |
| π i (in %)             | 90 . 0340 | 8 . 4846   | 1 . 3095   | 0 . 1478   | 0 . 0241   |
| π glyph[star] i (in %) | 90 . 0340 | 98 . 5186  | 99 . 8281  | 99 . 9759  | 100 . 0000 |

where π glyph[star] i = ∑ i j =1 π i is the percentage of variance explained by the top i eigenvectors. The first three factors are the level, slope and convexity factors. We have represented them in Figure 3.3. They differ slightly from those reported in TR-RPB on page 197, because the set of maturities is different. Note also that the convexity factor is the opposite of the one obtained in TR-RPB because eigenvectors are not signed.

- (c) Let V Λ V glyph[latticetop] be the eigendecomposition of Σ. We have A = V , Ω = Λ and D = 0 . The risk contribution of the j th factor is then (TRRPB, page 142):

<!-- formula-not-decoded -->

We obtain the following risk decomposition:

| PCA factor   | y j       | MR j      | RC j     | RC glyph[star] j   |
|--------------|-----------|-----------|----------|--------------------|
| F 1          | - 11 . 22 | - 0 . 94% | 10 . 60% | 99 . 03%           |
| F 2          | - 3 . 54  | - 0 . 03% | 0 . 10%  | 0 . 93%            |
| F 3          | 1 . 99    | 0 . 00%   | 0 . 00%  | 0 . 05%            |
| F 4          | 0 . 61    | 0 . 00%   | 0 . 00%  | 0 . 00%            |
| F 5          | 0 . 20    | 0 . 00%   | 0 . 00%  | 0 . 00%            |
| VaR α ( x )  | 10 . 70%  | 10 . 70%  | 10 . 70% | 10 . 70%           |

We notice that most of the risk is explained by the level factor (about 99%).

FIGURE 3.3 : Representation of the first three PCA factors

<!-- image -->

- (d) The ERC portfolio is the following:

whereas its risk decomposition with respect to PCA factors is:

| T i         | n i      | MR i     | RC i     | RC glyph[star] i   |
|-------------|----------|----------|----------|--------------------|
| 1Y          | 14 . 08  | 0 . 26%  | 3 . 71%  | 20 . 00%           |
| 3Y          | 2 . 95   | 1 . 26%  | 3 . 71%  | 20 . 00%           |
| 5Y          | 1 . 66   | 2 . 24%  | 3 . 71%  | 20 . 00%           |
| 7Y          | 1 . 25   | 2 . 96%  | 3 . 71%  | 20 . 00%           |
| 10Y         | 1 . 00   | 3 . 71%  | 3 . 71%  | 20 . 00%           |
| VaR α ( x ) | 18 . 54% | 18 . 54% | 18 . 54% | 18 . 54%           |

We notice that the ERC portfolio is more exposed to the slope factor than the previous EW portfolio.

| PCA factor   | y j       | MR j      | RC j     | RC glyph[star] j   |
|--------------|-----------|-----------|----------|--------------------|
| F 1          | - 19 . 36 | - 0 . 94% | 18 . 21% | 98 . 22%           |
| F 2          | 8 . 28    | 0 . 04%   | 0 . 31%  | 1 . 69%            |
| F 3          | 4 . 90    | 0 . 00%   | 0 . 02%  | 0 . 09%            |
| F 4          | 0 . 09    | 0 . 00%   | 0 . 00%  | 0 . 00%            |
| F 5          | 0 . 07    | 0 . 00%   | 0 . 00%  | 0 . 00%            |
| VaR α ( x )  | 18 . 54%  | 18 . 54%  | 18 . 54% | 18 . 54%           |

- (e) We suppose now that portfolio x is equal to the eigenvector v i . In the following table, we have reported the normalized risk contributions RC glyph[star] j :

| PCA factor   | v 1      | v 2      | v 3      | v 4      | v 5      |
|--------------|----------|----------|----------|----------|----------|
| F 1          | 98 . 72% | 81 . 43% | 55 . 57% | 22 . 62% | 14 . 62% |
| F 2          | 1 . 24%  | 17 . 24% | 28 . 41% | 23 . 43% | 17 . 07% |
| F 3          | 0 . 04%  | 1 . 32%  | 15 . 72% | 26 . 63% | 15 . 44% |
| F 4          | 0 . 00%  | 0 . 01%  | 0 . 29%  | 27 . 16% | 6 . 75%  |
| F 5          | 0 . 00%  | 0 . 00%  | 0 . 00%  | 0 . 17%  | 46 . 13% |

We notice that the risk contribution of the level factor decreases when we consider higher orders of eigenvectors. For instance, the risk contribution is equal to 14 . 62% if the portfolio is the fifth eigenvector whereas it is equal to 98 . 72% if the portfolio is the first eigenvector. We also observe that the risk contribution RC glyph[star] j of the j th factor is generally high when the portfolio corresponds to the j th eigenvector.

## 3.6 Credit risk analysis of sovereign bond portfolios

1. We recall that the credit risk measure of a bond portfolio is (TR-RPB, page 227): √

<!-- formula-not-decoded -->

where Σ = (Σ i,j ) and Σ i,j is the credit covariance between the bond i and the bond j . We have:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

where D i is the duration of bond i .

- (a) We obtain the following results:

| Bond        | x (1) i   | MR i    | RC i    | RC glyph[star] i   |
|-------------|-----------|---------|---------|--------------------|
| 1           | 10        | 0 . 022 | 0 . 221 | 14 . 8%            |
| 2           | 12        | 0 . 012 | 0 . 147 | 9 . 8%             |
| 3           | 8         | 0 . 066 | 0 . 526 | 35 . 2%            |
| 4           | 7         | 0 . 086 | 0 . 602 | 40 . 2%            |
| R ( x (1) ) | 1 . 495   | 1 . 495 | 1 . 495 | 1 . 495            |

- (b) We obtain the following results:
- (c) The portfolio is now composed by two bonds per country, i.e. eight bonds. The correlation matrix becomes:

| Bond        | x (2) i   | MR i    | RC i    | RC glyph[star] i   |
|-------------|-----------|---------|---------|--------------------|
| 1           | 8         | 0 . 023 | 0 . 186 | 6 . 6%             |
| 2           | 8         | 0 . 010 | 0 . 084 | 3 . 0%             |
| 3           | 12        | 0 . 065 | 0 . 785 | 27 . 6%            |
| 4           | 14        | 0 . 128 | 1 . 788 | 62 . 9%            |
| R ( x (2) ) | 2 . 843   | 2 . 843 | 2 . 843 | 2 . 843            |

<!-- formula-not-decoded -->

We obtain the following results:

| Bond          | x (1+2) i   | MR i    | RC i    | RC glyph[star] i   |
|---------------|-------------|---------|---------|--------------------|
| 1 (#1)        | 10          | 0 . 021 | 0 . 210 | 4 . 8%             |
| 2 (#1)        | 12          | 0 . 012 | 0 . 141 | 3 . 3%             |
| 3 (#1)        | 8           | 0 . 065 | 0 . 520 | 12 . 0%            |
| 4 (#1)        | 7           | 0 . 088 | 0 . 618 | 14 . 3%            |
| 1 (#2)        | 8           | 0 . 024 | 0 . 192 | 4 . 4%             |
| 2 (#2)        | 8           | 0 . 011 | 0 . 086 | 2 . 0%             |
| 3 (#2)        | 12          | 0 . 066 | 0 . 793 | 18 . 3%            |
| 4 (#2)        | 14          | 0 . 126 | 1 . 769 | 40 . 9%            |
| R ( x (1+2) ) | 4 . 329     | 4 . 329 | 4 . 329 | 4 . 329            |

We notice that R ( x (1+2) ) glyph[similarequal]R ( x (1) ) + R ( x (2) ) . The diversification effect is limited because the two portfolios x (1) and x (2) are highly correlated:

<!-- formula-not-decoded -->

- (d) The notional of the meta-bond for the country i is the sum of notional of the two bonds, which belong to this country:

<!-- formula-not-decoded -->

Its duration is the weighted average:

<!-- formula-not-decoded -->

We obtain the following results:

| Bond        | x (3) i   | D (3) i   | MR i    | RC i    | RC glyph[star] i   |
|-------------|-----------|-----------|---------|---------|--------------------|
| 1           | 18        | 6 . 600   | 0 . 022 | 0 . 402 | 9 . 3%             |
| 2           | 20        | 7 . 260   | 0 . 011 | 0 . 227 | 5 . 2%             |
| 3           | 20        | 6 . 460   | 0 . 066 | 1 . 313 | 30 . 3%            |
| 4           | 21        | 7 . 467   | 0 . 114 | 2 . 387 | 55 . 1%            |
| R ( x (3) ) | 4 . 329   | 4 . 329   | 4 . 329 | 4 . 329 | 4 . 329            |

Let us consider the results of the previous question. If we aggregate the risk contributions by countries, we obtain:

| Country   |   x (1+2) j | RC j    | RC glyph[star] j   |
|-----------|-------------|---------|--------------------|
| France    |          18 | 0 . 402 | 9 . 3%             |
| Germany   |          20 | 0 . 227 | 5 . 2%             |
| Italy     |          20 | 1 . 313 | 30 . 3%            |
| Spain     |          21 | 2 . 387 | 55 . 1%            |

We notice that we have exactly the same results. We can postulate the hypothesis that computing the risk contributions based on the portfolio in its entirety is equivalent to compute the risk contributions by considering one meta-bond by country.

- (e) The notional invested in each country is very close to 20 billions of dollars. However, most of the credit risk in concentrated in Italian and Spanish bonds. Indeed, these two countries represent about 85% of the credit risk of the portfolio.
2. (a) The last two assets are perfectly correlated. It means that:

<!-- formula-not-decoded -->

If i &lt; n , we have:

<!-- formula-not-decoded -->

For the last two assets, we have:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

because ρ n,j = ρ n +1 ,j .

- (b) We have:

<!-- formula-not-decoded -->

- (c) By construction, we have:

<!-- formula-not-decoded -->

For i &lt; n , RC i ( y ) = RC i ( x ) implies then:

<!-- formula-not-decoded -->

If the previous constraints are verified and if we assume that ρ ′ i,n = ρ i,n , we deduce that the restriction RC n ( y ) = RC n ( x )+ RC n +1 ( x ) is satisfied too:

<!-- formula-not-decoded -->

A solution of the system (3.3) is:

<!-- formula-not-decoded -->

In fact, the asset universe and the portfolio are the same for i &lt; n . The only change concerns the n -th asset.

- (d) It suffices to choose an arbitrary value for σ ′ n and we have:

<!-- formula-not-decoded -->

It implies that there are infinite solutions. If we set y n = x n + x n +1 , we obtain:

<!-- formula-not-decoded -->

In this case, the volatility σ ′ n of the n -th asset is a weighted average of the volatilities of the last two assets. If σ ′ n = σ n + σ n +1 , we obtain:

<!-- formula-not-decoded -->

The weight y n of the n -th asset is a weighted average of the weights of the last two assets. From a financial point of view, we prefer the first solution y n = x n + x n +1 , because the exposures of the portfolio y are coherent with the exposures of the portfolio x .

- (e) We obtain the following results (expressed in %) for portfolio x :

| Asset   | x i     | MR i    | RC i    | RC glyph[star] i   |
|---------|---------|---------|---------|--------------------|
| 1       | 20 . 00 | 8 . 82  | 1 . 76  | 11 . 60            |
| 2       | 30 . 00 | 14 . 85 | 4 . 46  | 29 . 28            |
| 3       | 10 . 00 | 18 . 40 | 1 . 84  | 12 . 09            |
| 4       | 10 . 00 | 23 . 86 | 2 . 39  | 15 . 68            |
| 5       | 30 . 00 | 15 . 90 | 4 . 77  | 31 . 35            |
| σ ( x ) | 15 . 22 | 15 . 22 | 15 . 22 | 15 . 22            |

If we consider the first solution, we have:

| Asset   | y i     | σ ′ i   | MR i    | RC i   | RC glyph[star] i   |
|---------|---------|---------|---------|--------|--------------------|
| 1       | 20 . 00 | 15 . 00 | 8 . 82  | 1 . 76 | 11 . 60            |
| 2       | 30 . 00 | 20 . 00 | 14 . 85 | 4 . 46 | 29 . 28            |
| 3       | 10 . 00 | 25 . 00 | 18 . 40 | 1 . 84 | 12 . 09            |
| 4 ′     | 40 . 00 | 22 . 50 | 17 . 89 | 7 . 16 | 47 . 03            |
| σ ( y ) |         |         | 15 . 22 |        |                    |

For the second solution, we obtain:

| Asset   | y i     | σ ′ i   | MR i    | RC i   | RC glyph[star] i   |
|---------|---------|---------|---------|--------|--------------------|
| 1       | 20 . 00 | 15 . 00 | 8 . 82  | 1 . 76 | 11 . 60            |
| 2       | 30 . 00 | 20 . 00 | 14 . 85 | 4 . 46 | 29 . 28            |
| 3       | 10 . 00 | 25 . 00 | 18 . 40 | 1 . 84 | 12 . 09            |
| 4 ′     | 18 . 00 | 50 . 00 | 39 . 76 | 7 . 16 | 47 . 03            |

Finally, if we impose y 4 = 80%, we have:

| Asset   | y i     | σ ′ i   | MR i    | RC i   | RC glyph[star] i   |
|---------|---------|---------|---------|--------|--------------------|
| 1       | 20 . 00 | 15 . 00 | 8 . 82  | 1 . 76 | 11 . 60            |
| 2       | 30 . 00 | 20 . 00 | 14 . 85 | 4 . 46 | 29 . 28            |
| 3       | 10 . 00 | 25 . 00 | 18 . 40 | 1 . 84 | 12 . 09            |
| 4 ′     | 80 . 00 | 11 . 25 | 8 . 95  | 7 . 16 | 47 . 03            |

- (f) The previous analysis shows that considering a meta-bond by country is equivalent to consider the complete universe of individual bonds.
3. To find the RB portfolios y , we proceed in two steps. First, we calculate the normalized portfolio ˜ y such that the weights are equal to 1. For that, we optimize the objective function (TR-RPB, page 102):

<!-- formula-not-decoded -->

Then, we deduce the portfolio y in the following way:

<!-- formula-not-decoded -->

- (a) We obtain the following results:

| Bond        | y (1) i   | MR i    | RC i    | RC glyph[star] i   |
|-------------|-----------|---------|---------|--------------------|
| 1           | 9 . 95    | 0 . 023 | 0 . 229 | 20 . 0%            |
| 2           | 17 . 62   | 0 . 013 | 0 . 229 | 20 . 0%            |
| 3           | 5 . 31    | 0 . 065 | 0 . 344 | 30 . 0%            |
| 4           | 4 . 12    | 0 . 083 | 0 . 344 | 30 . 0%            |
| R ( y (1) ) | 1 . 145   | 1 . 145 | 1 . 145 | 1 . 145            |

- (b) We obtain the following results:
- (c) We obtain the following results:

| Bond        | y (2) i   | MR i    | RC i    | RC glyph[star] i   |
|-------------|-----------|---------|---------|--------------------|
| 1           | 10 . 15   | 0 . 026 | 0 . 268 | 20 . 0%            |
| 2           | 22 . 37   | 0 . 012 | 0 . 268 | 20 . 0%            |
| 3           | 6 . 11    | 0 . 066 | 0 . 401 | 30 . 0%            |
| 4           | 3 . 37    | 0 . 119 | 0 . 401 | 30 . 0%            |
| R ( y (2) ) | 1 . 338   | 1 . 338 | 1 . 338 | 1 . 338            |

| Bond          | y (1+2) i   | MR i    | RC i    | RC glyph[star] i   |
|---------------|-------------|---------|---------|--------------------|
| 1 (#1)        | 9 . 95      | 0 . 023 | 0 . 229 | 9 . 2%             |
| 2 (#1)        | 17 . 62     | 0 . 013 | 0 . 229 | 9 . 2%             |
| 3 (#1)        | 5 . 31      | 0 . 065 | 0 . 344 | 13 . 8%            |
| 4 (#1)        | 4 . 12      | 0 . 083 | 0 . 344 | 13 . 8%            |
| 1 (#2)        | 10 . 15     | 0 . 026 | 0 . 268 | 10 . 8%            |
| 2 (#2)        | 22 . 37     | 0 . 012 | 0 . 268 | 10 . 8%            |
| 3 (#2)        | 6 . 11      | 0 . 066 | 0 . 401 | 16 . 2%            |
| 4 (#2)        | 3 . 37      | 0 . 119 | 0 . 401 | 16 . 2%            |
| R ( y (1+2) ) | 2 . 483     | 2 . 483 | 2 . 483 | 2 . 483            |

If we aggregate the exposures by country, we have:

| Country   | y (1+2) j   | RC j    | RC glyph[star] j   |
|-----------|-------------|---------|--------------------|
| France    | 20 . 10     | 0 . 497 | 20 . 0%            |
| Germany   | 39 . 99     | 0 . 497 | 20 . 0%            |
| Italy     | 11 . 42     | 0 . 745 | 30 . 0%            |
| Spain     | 7 . 49      | 0 . 745 | 30 . 0%            |

- (d) The optimization program becomes:

<!-- formula-not-decoded -->

In fact, we have specified four constraints on the risk contributions (one by country), but we have eight unknown variables. It is obvious that there are several solutions. The problem with the meta-bonds is that their characteristics depend on the weights of the portfolio. For instance, in Question 1(c), we have specified the duration of the meta-bond i as follows:

<!-- formula-not-decoded -->

If we assume that:

<!-- formula-not-decoded -->

we see that we face an endogeneity problem because the duration of the meta-bond depends on the solution of the RB optimization problem. Nevertheless, the analysis conducted in Question 2(d) helps us to propose a practical solution. The idea is to specify the meta-bonds using Equation (3.4) and not Equation (3.5). It means that we maintain the same proportion of individual bonds in the portfolio ˜ y than previously. In this case, we obtain the following results:

| Country   | y (4) j   | MR j    | RC j    | RC glyph[star] j   |
|-----------|-----------|---------|---------|--------------------|
| France    | 20 . 51   | 0 . 025 | 0 . 502 | 20 . 0%            |
| Germany   | 39 . 93   | 0 . 013 | 0 . 502 | 20 . 0%            |
| Italy     | 11 . 54   | 0 . 065 | 0 . 754 | 30 . 0%            |
| Spain     | 7 . 02    | 0 . 107 | 0 . 754 | 30 . 0%            |

To obtain the allocation in terms of bonds, we define the portfolio y (5) as follows:

<!-- formula-not-decoded -->

where w is the vector such that:

<!-- formula-not-decoded -->

This allocation principle is derived from the specification of the meta-bonds. Finally, we obtain:

| Bond        | y (5) i   | MR i    | RC i    | RC glyph[star] i   |
|-------------|-----------|---------|---------|--------------------|
| 1 (#1)      | 11 . 39   | 0 . 023 | 0 . 262 | 10 . 4%            |
| 2 (#1)      | 23 . 96   | 0 . 013 | 0 . 311 | 12 . 4%            |
| 3 (#1)      | 4 . 62    | 0 . 065 | 0 . 299 | 11 . 9%            |
| 4 (#1)      | 2 . 34    | 0 . 083 | 0 . 195 | 7 . 8%             |
| 1 (#2)      | 9 . 11    | 0 . 026 | 0 . 240 | 9 . 6%             |
| 2 (#2)      | 15 . 97   | 0 . 012 | 0 . 191 | 7 . 6%             |
| 3 (#2)      | 6 . 93    | 0 . 066 | 0 . 455 | 18 . 1%            |
| 4 (#2)      | 4 . 68    | 0 . 119 | 0 . 559 | 22 . 2%            |
| R ( y (5) ) | 2 . 512   | 2 . 512 | 2 . 512 | 2 . 512            |

This solution is different from the previous merged portfolio. We have then found at least two solutions. By the property of the Euler

allocation, it implies that every combination of these two solutions is also another solution. It means that there are infinite solutions to this problem.

## 3.7 Risk contributions of long-short portfolios

1. (a) We have:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Finally, we get:

and:

<!-- formula-not-decoded -->

- (b) The inequality RC 2 ≤ 0 implies that:

<!-- formula-not-decoded -->

We distinguish two cases. If x 1 ρ &lt; 0, we get x 2 ∈ [0 , -x 1 ρσ 1 /σ 2 ]. If x 1 ρ &gt; 0, the solution set becomes [ -x 1 ρσ 1 /σ 2 , 0]. We notice that if the risk contribution is negative for a negative (resp. positive) value of x 2 , it cannot be negative for a positive (resp. negative) value of x 2 .

- (c) The relationship between x 2 and RC 2 is reported in Figure 3.4.

Exercises related to risk parity applications

FIGURE 3.4 : Risk contribution RC 2

<!-- image -->

## 2. (a) We have:

| Asset   | x i         | MR i       | RC i     | RC glyph[star] i   |
|---------|-------------|------------|----------|--------------------|
| 1       | 100 . 00%   | 4 . 73%    | 4 . 73%  | 10 . 66%           |
| 2       | - 100 . 00% | - 3 . 94%  | 3 . 94%  | 8 . 88%            |
| 3       | 100 . 00%   | 12 . 50%   | 12 . 50% | 28 . 17%           |
| 4       | - 100 . 00% | - 20 . 50% | 20 . 50% | 46 . 19%           |
| 5       | 100 . 00%   | 1 . 01%    | 1 . 01%  | 2 . 28%            |
| 6       | - 100 . 00% | - 1 . 69%  | 1 . 69%  | 3 . 81%            |
| σ ( x ) |             |            | 44 . 38% |                    |

- (b) The covariance matrix of the long-short assets is A Σ A glyph[latticetop] with:

<!-- formula-not-decoded -->

We deduce that the volatilities of the long-short assets are 20 . 62%, 38 . 67% and 10 . 95% whereas the correlation matrix is:

<!-- formula-not-decoded -->

Finally, the risk decomposition is:

| L/S asset   | y i       | MR i     | RC i     | RC glyph[star] i   |
|-------------|-----------|----------|----------|--------------------|
| 1           | 100 . 00% | 8 . 67%  | 8 . 67%  | 19 . 54%           |
| 2           | 100 . 00% | 33 . 01% | 33 . 01% | 74 . 37%           |
| 3           | 100 . 00% | 2 . 70%  | 2 . 70%  | 6 . 09%            |
| σ ( y )     | 44 . 38%  | 44 . 38% | 44 . 38% | 44 . 38%           |

- (c) The ERC portfolio is:

| L/S asset   | y i      | MR i     | RC i     | RC glyph[star] i   |
|-------------|----------|----------|----------|--------------------|
| 1           | 29 . 81% | 11 . 51% | 3 . 43%  | 33 . 33%           |
| 2           | 15 . 63% | 21 . 95% | 3 . 43%  | 33 . 33%           |
| 3           | 54 . 56% | 6 . 29%  | 3 . 43%  | 33 . 33%           |
| σ ( y )     | 10 . 29% | 10 . 29% | 10 . 29% | 10 . 29%           |

If we don't take into account the correlations, we obtain a similar portfolio:

| L/S asset   | y i      | MR i     | RC i     | RC glyph[star] i   |
|-------------|----------|----------|----------|--------------------|
| 1           | 29 . 28% | 11 . 90% | 3 . 49%  | 33 . 33%           |
| 2           | 15 . 61% | 22 . 32% | 3 . 49%  | 33 . 33%           |
| 3           | 55 . 11% | 6 . 32%  | 3 . 49%  | 33 . 33%           |
| σ ( y )     | 10 . 46% | 10 . 46% | 10 . 46% | 10 . 46%           |

- (d) The risk allocation with respect to the six assets is:

| Asset   | x i        | MR i       | RC i     | RC glyph[star] i   |
|---------|------------|------------|----------|--------------------|
| 1       | 29 . 81%   | 5 . 32%    | 1 . 59%  | 15 . 41%           |
| 2       | - 29 . 81% | - 6 . 19%  | 1 . 84%  | 17 . 92%           |
| 3       | 15 . 63%   | 7 . 29%    | 1 . 14%  | 11 . 07%           |
| 4       | - 15 . 63% | - 14 . 66% | 2 . 29%  | 22 . 26%           |
| 5       | 54 . 56%   | 2 . 88%    | 1 . 57%  | 15 . 28%           |
| 6       | - 54 . 56% | - 3 . 41%  | 1 . 86%  | 18 . 06%           |
| σ ( x ) |            |            | 10 . 29% |                    |

We notice that we do not have RC 1 = RC 2 , RC 3 = RC 4 and RC 5 = RC 6 .

- (e) A first route is to perform an optimization by tacking into account the weight constraints x 1 x 2 &lt; 0, x 3 x 4 &lt; 0, x 5 x 6 &lt; 0. Nevertheless, if there is a solution x to this problem, the portfolio y = αx is also a solution (TR-RPB, page 256). This is why we need to impose that:

<!-- formula-not-decoded -->

with c a positive scalar. For example, if c = 4%, we obtain the

following portfolio:

| Asset   | x i         | MR i       | RC i     | RC glyph[star] i   |
|---------|-------------|------------|----------|--------------------|
| 1       | 64 . 77%    | 5 . 91%    | 3 . 82%  | 17 . 09%           |
| 2       | - 64 . 77%  | - 5 . 66%  | 3 . 67%  | 16 . 39%           |
| 3       | 38 . 90%    | 9 . 48%    | 3 . 69%  | 16 . 47%           |
| 4       | - 30 . 42%  | - 12 . 36% | 3 . 76%  | 16 . 80%           |
| 5       | 115 . 20%   | 2 . 88%    | 3 . 32%  | 14 . 84%           |
| 6       | - 123 . 68% | - 3 . 33%  | 4 . 12%  | 18 . 41%           |
| σ ( x ) |             |            | 22 . 38% |                    |

We notice that this portfolio does not match the constraints. In fact, this optimization problem is tricky from a numerical point of view. A second route consists in using the following parametrization y = Ax with:

<!-- formula-not-decoded -->

We have then transformed the assets and the new covariance matrix is A Σ A glyph[latticetop] . We can then compute the ERC portfolio y and deduce the long-short portfolio x = A -1 y . In this case, we obtain a long-short portfolio that matches all the constraints:

| Asset   | x i        | MR i       | RC i    | RC glyph[star] i   |
|---------|------------|------------|---------|--------------------|
| 1       | 14 . 29%   | 5 . 95%    | 0 . 85% | 16 . 67%           |
| 2       | - 15 . 03% | - 5 . 66%  | 0 . 85% | 16 . 67%           |
| 3       | 8 . 94%    | 9 . 51%    | 0 . 85% | 16 . 67%           |
| 4       | - 6 . 96%  | - 12 . 23% | 0 . 85% | 16 . 67%           |
| 5       | 27 . 68%   | 3 . 07%    | 0 . 85% | 16 . 67%           |
| 6       | - 27 . 10% | - 3 . 14%  | 0 . 85% | 16 . 67%           |
| σ ( x ) |            |            | 5 . 11% |                    |

Note that solution x is not unique and every portfolio of the form y = αx is also a solution.

## 3.8 Risk parity funds

1. (a) The RP portfolio is defined as follows:

<!-- formula-not-decoded -->

We obtain the following results:

| Date    | 1999     | 2002     | 2005     | 2007     | 2008     | 2010     |
|---------|----------|----------|----------|----------|----------|----------|
| S       | 23 . 89% | 18 . 75% | 38 . 35% | 23 . 57% | 18 . 07% | 22 . 63% |
| B       | 52 . 81% | 52 . 71% | 43 . 60% | 55 . 45% | 61 . 35% | 55 . 02% |
| C       | 23 . 29% | 28 . 54% | 18 . 05% | 20 . 98% | 20 . 58% | 22 . 36% |
| σ ( x ) | 4 . 83%  | 6 . 08%  | 6 . 26%  | 5 . 51%  | 11 . 64% | 8 . 38%  |

- (b) In the ERC portfolio, the risk contributions are equal for all the assets:

<!-- formula-not-decoded -->

with:

<!-- formula-not-decoded -->

We obtain the following results:

| Date    | 1999     | 2002     | 2005     | 2007     | 2008     | 2010     |
|---------|----------|----------|----------|----------|----------|----------|
| S       | 23 . 66% | 18 . 18% | 37 . 85% | 23 . 28% | 17 . 06% | 20 . 33% |
| B       | 53 . 12% | 58 . 64% | 43 . 18% | 59 . 93% | 66 . 39% | 59 . 61% |
| C       | 23 . 22% | 23 . 18% | 18 . 97% | 16 . 79% | 16 . 54% | 20 . 07% |
| σ ( x ) | 4 . 82%  | 5 . 70%  | 6 . 32%  | 5 . 16%  | 10 . 77% | 7 . 96%  |

- (c) We notice that σ ( x erc ) ≤ σ ( x rp ) except for the year 2005. This date corresponds to positive correlations between assets. Moreover, the correlation between stocks and bonds is the highest. Starting from the RP portfolio, it is then possible to approach the ERC portfolio by reducing the weights of stocks and bonds and increasing the weight of commodities. At the end, we find an ERC portfolio that has a slightly higher volatility.
- (d) The volatility of the RP portfolio is:

<!-- formula-not-decoded -->

where ¯ ρ is the average correlation between asset returns. For the

marginal risk, we obtain:

<!-- formula-not-decoded -->

where ¯ ρ i is the average correlation of asset i with the other assets (including itself). The expression of the risk contribution is then:

<!-- formula-not-decoded -->

We deduce that the normalized risk contribution is:

<!-- formula-not-decoded -->

## (e) We obtain the following normalized risk contributions:

| Date   | 1999     | 2002     | 2005     | 2007     | 2008     | 2010     |
|--------|----------|----------|----------|----------|----------|----------|
| S      | 33 . 87% | 34 . 96% | 34 . 52% | 32 . 56% | 34 . 45% | 36 . 64% |
| B      | 32 . 73% | 20 . 34% | 34 . 35% | 24 . 88% | 24 . 42% | 26 . 70% |
| C      | 33 . 40% | 44 . 69% | 31 . 14% | 42 . 57% | 41 . 13% | 36 . 67% |

We notice that the risk contributions are not exactly equal for all the assets. Generally, the risk contribution of bonds is lower than the risk contribution of equities, which is itself lower than the risk contribution of commodities.

2. (a) We obtain the following RB portfolios:
2. (b) To compute the implied risk premium ˜ π i , we use the following formula (TR-RPB, page 274):

| Date   | b i   | 1999     | 2002     | 2005     | 2007     | 2008     | 2010     |
|--------|-------|----------|----------|----------|----------|----------|----------|
| S      | 45%   | 26 . 83% | 22 . 14% | 42 . 83% | 27 . 20% | 20 . 63% | 25 . 92% |
| B      | 45%   | 59 . 78% | 66 . 10% | 48 . 77% | 66 . 15% | 73 . 35% | 67 . 03% |
| C      | 10%   | 13 . 39% | 11 . 76% | 8 . 40%  | 6 . 65%  | 6 . 02%  | 7 . 05%  |
| S      | 70%   | 40 . 39% | 29 . 32% | 65 . 53% | 39 . 37% | 33 . 47% | 46 . 26% |
| B      | 10%   | 37 . 63% | 51 . 48% | 19 . 55% | 47 . 18% | 52 . 89% | 37 . 76% |
| C      | 20%   | 21 . 98% | 19 . 20% | 14 . 93% | 13 . 45% | 13 . 64% | 15 . 98% |
| S      | 20%   | 17 . 55% | 16 . 02% | 25 . 20% | 18 . 78% | 12 . 94% | 13 . 87% |
| B      | 70%   | 69 . 67% | 71 . 70% | 66 . 18% | 74 . 33% | 80 . 81% | 78 . 58% |
| C      | 10%   | 12 . 78% | 12 . 28% | 8 . 62%  | 6 . 89%  | 6 . 24%  | 7 . 55%  |
| S      | 25%   | 21 . 69% | 15 . 76% | 34 . 47% | 20 . 55% | 14 . 59% | 16 . 65% |
| B      | 25%   | 48 . 99% | 54 . 03% | 39 . 38% | 55 . 44% | 61 . 18% | 53 . 98% |
| C      | 50%   | 29 . 33% | 30 . 21% | 26 . 15% | 24 . 01% | 24 . 22% | 29 . 37% |

<!-- formula-not-decoded -->

where SR( x | r ) is the Sharpe ratio of the portfolio. We obtain the following results:

| Date   | b i   |         | 1999        | 2002        | 2005        | 2007     | 2008 2010   |
|--------|-------|---------|-------------|-------------|-------------|----------|-------------|
| S      | 45%   | 3 .     | 19% 4 . 60% | 2 . 49%     | 3 . 15%     | 8 . 64%  | 5 . 20%     |
| B      | 45%   | 1       | . 43%       | 1 . 54% 2 . | 19% 1 . 29% | 2 . 43%  | 2 . 01%     |
| C      | 10%   | 1 . 42% | 1 . 92%     | 2 . 82%     | 2 . 86%     | 6 . 58%  | 4 . 24%     |
| S      | 70%   | 4 . 05% | 6 . 45%     | 2 . 86%     | 4 . 31%     | 11 . 56% | 6 . 32%     |
| B      | 10%   | 0 . 62% | 0 . 52%     | 1 . 37%     | 0 . 51%     | 1 . 04%  | 1 . 11%     |
| C      | 20%   | 2 . 13% | 2 . 81%     | 3 . 59%     | 3 . 61%     | 8 . 11%  | 5 . 23%     |
| S      | 20%   | 2 . 06% | 2 . 68%     | 1 . 91%     | 1 . 93%     | 5 . 61%  | 3 . 91%     |
| B      | 70%   | 1 . 82% | 2 . 10%     | 2 . 54%     | 1 . 71%     | 3 . 14%  | 2 . 42%     |
| C      | 10%   | 1 . 42% | 1 . 75%     | 2 . 79%     | 2 . 64%     | 5 . 82%  | 3 . 60%     |
| S      | 25%   | 2 . 33% | 3 . 78%     | 1 . 98%     | 2 . 74%     | 8 . 06%  | 5 . 13%     |
| B      | 25%   | 1 . 03% | 1 . 10%     | 1 . 74%     | 1 . 02%     | 1 . 92%  | 1 . 58%     |
| C      | 50%   | 3 . 45% | 3 . 95%     | 5 . 23%     | 4 . 69%     | 9 . 71%  | 5 . 82%     |

- (c) We have:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We deduce that:

x i is generally an increasing function of b i . As a consequence, the relationship between the risk budgets b i and the risk premiums ˜ π i is not necessarily increasing. However, we notice that the bigger the risk budget, the higher the risk premium. This is easily explained. If an investor allocates more risk budget to one asset class than another investor, he thinks that the risk premium of this asset class is higher than the other investor. However, we must be careful. This interpretation is valid if we compare two sets of risk budgets. It is false if we compare the risk budgets among themselves. For instance, if we consider the third parameter set, the risk budget of bonds is 70% whereas the risk budget of stocks is 20%. It does not mean that the risk premium of bonds is higher than the risk premium of equities. In fact, we observe the contrary. If we would like to compare risk budgets among themselves, the right measure is the implied Sharpe ratio, which is equal to:

<!-- formula-not-decoded -->

For instance, if we consider the most diversified portfolio, the marginal risk is proportional to the volatility and we retrieve the result that Sharpe ratios are equal if the MDP is optimal.

## 3.9 Frazzini-Pedersen model

1. (a) The Lagrange function of the optimization problem is:

<!-- formula-not-decoded -->

where λ j is the Lagrange multiplier associated with the constraint m j ( x glyph[latticetop] j P t ) ≤ W j . The solution x j then verifies the first-order condition:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

138

- (b) At the equilibrium, we have:

<!-- formula-not-decoded -->

Frazzini and Pedersen (2010) introduce the notations:

<!-- formula-not-decoded -->

and:

<!-- formula-not-decoded -->

We finally obtain:

<!-- formula-not-decoded -->

because:

<!-- formula-not-decoded -->

- (c) The equilibrium prices are then given by:

<!-- formula-not-decoded -->

It follows that:

<!-- formula-not-decoded -->

- (d) Following Frazzini and Pedersen (2010), the asset return R i,t +1 satisfies the following equation:

<!-- formula-not-decoded -->

We know that:

<!-- formula-not-decoded -->

Let ¯ w i = (¯ x i P i,t ) / (¯ x ᵀ P t ) be the weight of asset i in the market portfolio. It follows that:

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

We finally obtain that:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

- (e) In the CAPM, the traditional relationship between the risk premium and the beta of asset i is:

<!-- formula-not-decoded -->

If we compare this equation with the expression obtained by Frazzini and Pedersen (2010), we notice the presence of a new term α i , which is Jensen's alpha. Moreover, α i is a decreasing function of β i .

- (a) The optimal value of φ is (TR-RPB, page 14):

<!-- formula-not-decoded -->

The tangency portfolio is then:

<!-- formula-not-decoded -->

The beta of asset i is defined as follows (TR-RPB, page 17):

<!-- formula-not-decoded -->

We can also compute the beta component of the risk premium:

<!-- formula-not-decoded -->

In our case, we obtain φ = 2 . 1473. The composition of the portfolio is (47 . 50% , 19 . 83% , 27 . 37% , 5 . 30%). We deduce that the expected return of the portfolio is µ ( x glyph[star] ) = 6 . 07%. Finally, we obtain the following results:

|   Asset | x glyph[star] i   | π i     | β i     | π ( e i | x glyph[star] )   |
|---------|-------------------|---------|---------|-----------------------------|
|       1 | 47 . 50%          | 3 . 00% | 0 . 737 | 3 . 00%                     |
|       2 | 19 . 83%          | 4 . 00% | 0 . 982 | 4 . 00%                     |
|       3 | 27 . 37%          | 6 . 00% | 1 . 473 | 6 . 00%                     |
|       4 | 5 . 30%           | 4 . 00% | 0 . 982 | 4 . 00%                     |

We verify that:

<!-- formula-not-decoded -->

- (b) We obtain the following portfolio weights 5 :

|   Asset | x i, 1   | x i, 2   | ¯ x i    |
|---------|----------|----------|----------|
|       1 | 47 . 50% | 15 . 82% | 42 . 21% |
|       2 | 19 . 83% | 3 . 72%  | 15 . 70% |
|       3 | 27 . 37% | 27 . 09% | 36 . 31% |
|       4 | 5 . 30%  | 3 . 37%  | 5 . 78%  |

The corresponding Lagrange coefficients are λ 1 = 0 . 9314% and λ 1 = 1 . 7178%. The expected return µ (¯ x ) of the market portfolio is 6 . 30%. Finally, we obtain the following results:

|   Asset | π i     | α i       | β i    | π ( e i | ¯ x   | α i + β i ( µ (¯ x ) - r )   |
|---------|---------|-----------|--------|-----------------|------------------------------|
|       1 | 3 . 00% | 0 . 32%   | 0 . 62 | 2 . 68%         | 3 . 00%                      |
|       2 | 4 . 00% | 0 . 07%   | 0 . 91 | 3 . 93%         | 4 . 00%                      |
|       3 | 6 . 00% | - 0 . 41% | 1 . 49 | 6 . 41%         | 6 . 00%                      |
|       4 | 4 . 00% | 0 . 07%   | 0 . 91 | 3 . 93%         | 4 . 00%                      |

5 For the second investor, the risky assets only represent 50% of his wealth.

- (c) The second investor has a cash constraint and invests only 50% of his wealth in risky assets. His portfolio is then highly exposed to the third asset. This implies that the market portfolio is overweighted in the third asset with respect to the tangency portfolio. This asset has then a negative alpha. At the opposite, the first asset has a positive alpha, because its beta is low and it is underweighted in the market portfolio.

## 3.10 Dynamic risk budgeting portfolios

1. (a) The optimization problem is:

<!-- formula-not-decoded -->

The first-order condition is:

<!-- formula-not-decoded -->

We have:

Finally, we obtain:

with:

<!-- formula-not-decoded -->

When the correlations are equal to zero, the optimal weights are proportional to the risk premium π i = µ i -r and inversely proportional to the variance σ 2 i of asset returns:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

142

(b) Let σ ( x ) = √ x glyph[latticetop] Σ x be the volatility of the portfolio. We have:

glyph[negationslash]

<!-- formula-not-decoded -->

- (c) When the correlations are equal to zero, we obtain:

<!-- formula-not-decoded -->

The RB portfolio satisfies:

or:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

We deduce that:

<!-- formula-not-decoded -->

The RB portfolio is the tangency portfolio when the risk budgets are proportional to the square of the Sharpe ratios:

<!-- formula-not-decoded -->

## 2. (a) If α = β = γ = δ = 0, we get:

<!-- formula-not-decoded -->

The risk budgets at time t are equal to the long-run risk budgets. However, it does not mean that the allocation is static, because it will depend on the covariance matrix. If α = β = γ = δ = 2, we get:

<!-- formula-not-decoded -->

These risk budgets correspond to those given by the tangency portfolio when the correlations are equal to zero.

- (b) If the correlations are equal to zero, we have:

<!-- formula-not-decoded -->

It implies that α = β = 0 and γ = δ = -2.

- (c) The long-run tangency portfolio is x glyph[star] 1 ( ∞ ) = 38 . 96%, x glyph[star] 2 ( ∞ ) = 25 . 97%, x glyph[star] 3 ( ∞ ) = 19 . 48% and x glyph[star] 4 ( ∞ ) = 15 . 58%. The risk budgets b i ( ∞ ) are all equal to 25% meaning that the long-run tangency portfolio is the ERC portfolio. The relationship between the parameters θ , the risk budgets b i ( t ) and the RB weights x i ( t ) is reported in Figure 3.5. The allocation at time t differs from the long-run allocation when the parameter θ increases. θ may then be viewed as a parameter that controls the relative weight of the tactical asset allocation with respect to the strategic asset (or long-run) allocation.

FIGURE 3.5 : Relationship between θ , b i ( t ) and x i ( t )

<!-- image -->

3. (a) The backtests are reported in Figure 3.6. We notice that the risk budgets change from one period to another period in the case of the dynamic risk parity strategy. However, the weights are not so far from those obtained with the ERC strategy. We also observe that the performance is better for the dynamic risk parity strategy whereas it has the same volatility than the ERC strategy.
2. (b) We have reported the evolution of equity weights in Figure 3.7. We notice that the tangency portfolio produces a higher turnover. Moreover, it is generally invested in only one asset class, either stocks or bonds.
3. (c) Results are given in Figure 3.8.
4. (d) We notice that the first simulation is based on the Sharpe ratio whereas the second simulation considers the risk premium. Nevertheless, the risk premium of stocks is not homogeneous to the risk premium of bonds. This is why it is better to use the Sharpe ratio.

FIGURE 3.6 : Simulation of the dynamic risk parity strategy

<!-- image -->

FIGURE 3.7 : Comparison of the weights

<!-- image -->

FIGURE 3.8 : Simulation of the second dynamic risk parity strategy

<!-- image -->