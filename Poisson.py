# Activity 1
import scipy.stats as stats
prob = 1 - stats.binom.cdf(6, 10, 0.5)
print('The probability of getting more than 6 heads in 10 coin flips is :', prob)

# Activity 2
prob1 = stats.poisson.pmf(6, 10)
print('Probability of raining for exactly 6 days:', prob1)

prob2 = stats.poisson.pmf(12,10) + stats.poisson.pmf(13, 10) + stats.poisson.pmf(14, 10)
print('Probability of raining for 12-14 days is:', prob2)

# Activity 3
prob3 = 1 - stats.poisson.cdf(20, 15)
print(prob3)

prob4 =  stats.poisson.cdf(21,15) - stats.poisson.cdf(16, 15)
print(prob4)

