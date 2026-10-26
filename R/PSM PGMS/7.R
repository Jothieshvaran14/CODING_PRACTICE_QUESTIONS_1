x <- c(2, 4, 6, 8, 10, 12, 14, 16, 18, 20)
y <- c(5, 8, 10, 12, 15, 18, 20, 22, 25, 28)

# Plot the data points
plot(x, y, main = "Scatter Plot", xlab = "X Values", ylab = "Y Values")

# Find the correlation coefficient
correlation_coefficient <- cor(x, y)
cat("Pearson Correlation Coefficient:", cor(x, y,method="pearson"), "\n")
cat("Kendall Correlation Coefficient:", cor(x, y,method="kendall"), "\n")
cat("spearman Correlation Coefficient:", cor(x, y,method="spearman"), "\n")
cat("Pearson Correlation Coefficient:", cor(x, y,method="pearson"), "\n")
#creating the matrix using above arrays
mat<-cbind(x,y)

#creating covariance matrix
cov_mat <- cov(mat)
print(cov_mat)

#creating correlation matrix
cor_mat<-cor(mat)
print(cor_mat)

#converting covariance matrix into correaltion matrix using cov2cor() method
print(cov2cor(cor_mat))
