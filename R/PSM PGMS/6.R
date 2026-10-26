#Linear Regression
x <- c(153, 169, 140, 186, 128,136, 178, 163, 152, 133)
y <- c(64, 81, 58, 91, 47, 57, 75, 72, 62, 49)
model <- lm(y~x)
print(model)
df <- data.frame(x = 182)
res <- predict(model, df)
cat("\nPredicted value of a person with height = 182")
print(res)
print(summary(res))
plot(x, y, main = "Height vs Weight Regression model")
abline(lm(y~x))
#Multiple Regression
input <- airquality[1:50, c("Ozone", "Wind", "Temp")]
model <- lm(Ozone~Wind + Temp,data = input)
cat("Regression model:\n")
plot(model)
cat("The coefficients of the model are:\n")
coefficients <- summary(model)$coefficients
for (i in 1:nrow(coefficients)) {
  cat(coefficients[i, 1], " = ", coefficients[i, 4], "\n")}

#Logarithmic Regression
model <- glm(formula = vs ~ wt,
             family = binomial,
             data = mtcars)

x <- seq(min(mtcars$wt),
         max(mtcars$wt),
         0.01)

y <- predict(model, list(wt = x),
             type = "response")

print(model)

plot(mtcars$wt, mtcars$vs, pch = 16,
     xlab = "Weight", ylab = "VS")
lines(x, y)