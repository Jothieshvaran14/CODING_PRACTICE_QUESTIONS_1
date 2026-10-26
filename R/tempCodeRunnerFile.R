#-------------------PIE CHART---------------------------
#data
categories <- c("Category A", "Category B", "Category C", "Category D")
values <- c(25, 40, 15, 20)

# Create a pie chart
pie(values, labels = categories, main = "Distribution of Categories")

#------------------3D PIE CHART-------------------------
# Install and load the necessary library
install.packages("plotrix")

# import the library
library(plotrix)

#data
x <- c(21, 62, 10,53)
lbl <- c("London","New York","Singapore","Mumbai")

# Plot the chart.
pie3D(x,labels = lbl,explode = 0.1, main = "Pie Chart of Countries ")

#------------------BAR CHART---------------------------
# data
categories <- c("Category A", "Category B", "Category C", "Category D")
values <- c(25, 40, 15, 20)

# Create a bar chart
barplot(values, names.arg = categories)

# ---- STACKED BAR CHART ----

values <- matrix(c(12, 30, 25, 33, 20, 10, 15, 25), nrow = 2)

colnames(values) <- c("Category 1", "Category 2", "Category 3", "Category 4")
rownames(values) <- c("Group 1", "Group 2")

# Create the stacked bar chart
barplot(values, beside = FALSE, col = c("blue", "red"),main = "Stacked Bar Chart", xlab = "Categories", ylab = "Values",legend.text = rownames(values))

# ---- BOX PLOT ----

# Define the data for the box plot
values <- list(
  "Category 1" = c(12, 15, 13, 20, 18),
  "Category 2" = c(30, 28, 32, 29, 31),
  "Category 3" = c(25, 27, 26, 24, 25),
  "Category 4" = c(33, 35, 32, 34, 33)
)

# Create the box plot
boxplot(values, col = c("blue", "red", "green", "yellow"),main = "Box Plot", xlab = "Categories", ylab = "Values")

# ---- HISTOGRAM ----

# Define the data for the histogram
values <- c(12, 15, 13, 20, 18, 30, 28, 32, 29, 31, 25, 27, 26, 24, 25, 33, 35, 32, 34, 33)

# Create the histogram
hist(values, col = "blue", main = "Histogram", xlab = "Values", ylab = "Frequency")

# ---- LINE GRAPH ----

# Define the data for the line graph
x_values <- c(1, 2, 3, 4, 5)
y_values <- c(12, 15, 13, 20, 18)

# Create the line graph
plot(x_values, y_values, type = "l", col = "blue",main = "Line Graph", xlab = "X Values", ylab = "Y Values")

# ---- MULTI LINE GRAPH ----

#generate an x-axis along with three data series
x <- c(1,2,3,4,5,6)
y1 <- c(2,4,7,9,12,19)
y2 <- c(1,5,9,8,9,13)

#plot the first data series using plot()
plot(x, y1, type="o", col="blue", )

#add second data series to the same chart using points() and lines()
points(x, y2, col="red")
lines(x, y2, col="red")


# ----SCATTER PLOT----

# Define the data for the scatter plot
x_values <- c(1, 2, 3, 4, 5)
y_values <- c(12, 15, 13, 20, 18)

# Create the scatter plot
plot(x_values, y_values, main = "Scatter Plot", xlab = "X Values", ylab = "Y Values")