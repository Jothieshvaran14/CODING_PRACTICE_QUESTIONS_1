size <- 10
prob <- 0.5
x <- 3
p <- 0.7
n <- 5

# Probability mass function (pmf)
probability_mass <- dnorm(x, size, prob)
cat("Probability mass for x =", x, ":", probability_mass, "\n")

# Cumulative distribution function (cdf)
cumulative_probability <- pnorm(x, size, prob)
cat("Cumulative probability for x =", x, ":", cumulative_probability, "\n")

# Quantile function (inverse cdf)
quantile_value <- qnorm(p, size, prob)

cat("Quantile value for p =", p, ":", quantile_value, "\n")

# Random sampling
random_sample <- rnorm(n, size, prob)
cat("Random samples:", random_sample, "\n")

# Create the normal distribution graph
x <- seq(0,50,by = 1)
y <- dnorm(x,50,0.5)
plot(x,y)
