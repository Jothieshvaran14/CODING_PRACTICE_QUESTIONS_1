size <- 10
prob <- 0.5
x <- 3
p <- 0.7
n <- 5

# Probability mass function (pmf)
probability_mass <- dbinom(x, size, prob)
cat("Probability mass for x =", x, ":", probability_mass, "\n")

# Cumulative distribution function (cdf)
cumulative_probability <- pbinom(x, size, prob)
cat("Cumulative probability for x =", x, ":", cumulative_probability, "\n")
# Quantile function (inverse cdf)

quantile_value <- qbinom(p, size, prob)
cat("Quantile value for p =", p, ":", quantile_value, "\n")

# Random sampling
random_sample <- rbinom(n, size, prob)
cat("Random samples:", random_sample, "\n")

# Create the binomial distribution graph
x <- seq(0,50,by = 1)
y <- dbinom(x,50,0.5)
plot(x,y)