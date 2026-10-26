print("abc")
print(12.5)
print(63L)
print(TRUE)
print(2 + 3i)
print(charToRaw('hello'))
v <- 5:13
print(v)
v <- 6.6:12.6
print(v)
print(seq(5, 9, by = 0.4))
s <- c('apple', 'red', '5', TRUE)
print(s)
t <- c("Sun", "Mon", "Tue", "Wed", "Thurs", "Fri", "Sat")
u <- t[c(2, 3, 6)]
print(u)
v <- t[c(TRUE, FALSE, FALSE, FALSE, FALSE, TRUE, FALSE)]
print(v)
x <- t[c(-2, -5)]
print(x)
v1 <- c(3, 8, 4, 5, 0, 11)
v2 <- c(4, 11, 2, 8, 1, 2)
print(v1+v2)
print(v1-v2)
print(v1*v2)
print(v1/v2)
v1 <- c(3, 8, 4, 5, 0, 11)
v2 <- c(4, 11)
add.result <- v1 + v2
print(add.result)
v <- c(3, 8, 4, 5, 0, 11, -9, 304)
sort.result <- sort(v)
print(sort.result)
revsort.result <- sort(v, decreasing = TRUE)
print(revsort.result)
list_data <- list("Red", "Green", c(21, 32, 11), TRUE, 51.23, 119.1)
print(list_data)
list_data <- list(c("Jan", "Feb", "Mar"), matrix(c(3, 9, 5, 1, -2, 8), nrow = 2), list("green", 12.3))
names(list_data) <- c("1st Quarter", "A_Matrix", "A Inner list")
print(list_data)

print(list_data[1])

print(list_data[3])

print(list_data$A_Matrix)

list_data[4] <- "New element"
print(list_data[4])
list_data[4] <- NULL
print(list_data[4])
list_data[3] <- "Updated element"
print(list_data[3])
list1 <- list(1, 2, 3)
list2 <- list("Sun", "Mon", "Tue")
merged.list <- c(list1, list2)
print(merged.list)
list1 <- list(1:5)
list2 <- list(10:14)
v1 <- unlist(list1)
v2 <- unlist(list2)
result <- v1 + v2
print(result)
M <- matrix(c(3:14), nrow = 4, byrow = TRUE)
print(M)
N <- matrix(c(3:14), nrow = 4, byrow = FALSE)
print(N)
rownames = c("row1", "row2", "row3", "row4")
colnames = c("col1", "col2", "col3")
P <- matrix(c(3:14), nrow = 4, byrow = TRUE, dimnames = list(rownames, colnames))
print(P)
print(P[1, 3])
print(P[2, ])
print(P[, 3])
matrix1 <- matrix(c(3, 9, -1, 4, 2, 6), nrow = 2)
print(matrix1)
matrix2 <- matrix(c(5, 2, 0, 9, 3, 4), nrow = 2)
print(matrix2)
print(matrix1 + matrix2)
print(matrix1 - matrix2)
print(matrix1 * matrix2)
print(matrix1 / matrix2)
vector1 <- c(5, 9, 3)
vector2 <- c(10, 11, 12, 13, 14, 15)
result <- array(c(vector1, vector2), dim = c(3, 3, 2))
print(result)
print(result[3, , 2])
print(result[1, 3, 1])
print(result[, , 2])
data <- c("East", "West", "East", "North", "North", "East", "West", "West", "West", "East", "North")
print(data)
print(is.factor(data))
factor_data <- factor(data)
print(factor_data)
print(is.factor(factor_data))
height <- c(132, 151, 162, 139, 166, 147, 122)
weight <- c(48, 49, 66, 53, 67, 52, 40)
gender <- c("male", "male", "female", "female", "male", "female", "male")
input_data <- data.frame(height, weight, gender)
print(input_data)
print(is.factor(input_data$gender))
v <- gl(3, 4, labels = c("Tampa", "Seattle", "Boston"))
print(v)
emp.data <- data.frame(
  emp_id = c(1:5),
  emp_name = c("Rick", "Dan", "Michelle", "Ryan", "Gary"),
  salary = c(623.3, 515.2, 611.0, 729.0, 843.25),
  start_date = as.Date(c("2012-01-01", "2013-09-23", "2014-11-15", "2014-05-11", "2015-03-27")),
  stringsAsFactors = FALSE
)
print(emp.data)
str(emp.data)
print(summary(emp.data))
result <- data.frame(emp.data$emp_name, emp.data$salary)
print(result)
result <- emp.data[1:2, ]
print(result)
emp.data$dept <- c("IT", "Operations", "IT", "HR", "Finance")
print(emp.data)
emp.newdata <- data.frame(
  emp_id = c(6:8),
  emp_name = c("Rasmi", "Pranab", "Tusar"),
  salary = c(578.0, 722.5, 632.8),
  start_date = as.Date(c("2013-05-21", "2013-07-30", "2014-06-17")),
  dept = c("IT", "Operations", "Finance"),
  stringsAsFactors = FALSE
)
emp.finaldata <- rbind(emp.data, emp.newdata)
print(emp.finaldata)