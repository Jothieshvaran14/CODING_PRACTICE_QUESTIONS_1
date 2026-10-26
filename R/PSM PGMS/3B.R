# Set the parameters
size <- 10
prob <- 0.5
x <- 3
p <- 0.7
n <- 5

# Probability mass function (pmf)
probability_mass <- dpois(x, size, prob)
cat("Probability mass for x =", x, ":", probability_mass, "\n")

# Cumulative distribution function (cdf)
cumulative_probability <- ppois(x, size, prob)
cat("Cumulative probability for x =", x, ":", cumulative_probability, "\n")

# Quantile function (inverse cdf)
quantile_value <- qpois(p, size, prob)
cat("Quantile value for p =", p, ":", quantile_value, "\n")

# Random sampling
random_sample <- rpois(n, size)
cat("Random samples:", random_sample, "\n")

# Create the Poisson distribution graph
x_values <- seq(0, 50, by = 1)
y_values <- ppois(x_values, size, prob)
plot(x_values, y_values, main = "Poisson Distribution", xlab = "X", ylab = "Cumulative Probability")