# Set seed for reproducibility
set.seed(42)

# One-sample Wilcoxon signed-rank test
sample_one <- rnorm(100, mean = 5, sd = 2)
result_one <- wilcox.test(sample_one, mu = 4.5)

# Display results for one-sample test
cat("One-sample Wilcoxon signed-rank test results:\n")
cat("W-statistic:", result_one$statistic, "\n")
cat("P-value:", result_one$p.value, "\n")

# Check for significance
if (result_one$p.value < 0.05) {
  cat("Reject the null hypothesis. Significant difference from the hypothesized median.\n")
} else {
  cat("Fail to reject the null hypothesis. No significant difference from the hypothesized median.\n")
}
# Two-sample Wilcoxon signed-rank test
sample1_two <- rnorm(100, mean = 5, sd = 2)
sample2_two <- rnorm(100, mean = 6, sd = 2)
result_two <- wilcox.test(sample1_two, sample2_two)

# Display results for two-sample test
cat("\nTwo-sample Wilcoxon signed-rank test results:\n")
cat("W-statistic:", result_two$statistic, "\n")
cat("P-value:", result_two$p.value, "\n")

# Check for significance
if (result_two$p.value < 0.05) {
  cat("Reject the null hypothesis. Significant difference between the two samples.\n")
} else {
  cat("Fail to reject the null hypothesis. No significant difference between the two samples.\n")
}
# Pearson correlation coefficient test
variable1 <- rnorm(100, mean = 5, sd = 2)
variable2 <- variable1 + rnorm(100, mean = 0, sd = 1)
cor_test_result <- cor.test(variable1, variable2, method = "pearson")

# Display results for correlation test
cat("\nCorrelation coefficient:", cor_test_result$estimate, "\n")
cat("P-value:", cor_test_result$p.value, "\n")
# Check for significance
if (cor_test_result$p.value < 0.05) {
  cat("Reject the null hypothesis. Significant correlation between the two variables.\n")
} else {
  cat("Fail to reject the null hypothesis. No significant correlation between the two variables.\n")
}
