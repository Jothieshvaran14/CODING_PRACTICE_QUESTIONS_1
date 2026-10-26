# Declare a rainfall vector
rainfall_chennai <- c(100, 120, 90, 80, 70, 110, 130, 140, 130, 160, 170, 180)
rainfall_madurai <- c(105, 90, 95, 85, 110, 103, 135, 100, 150, 167, 177, 188)

# Convert the vector into a time series
rainfall_chennai.timeseries <- ts(rainfall_chennai, start=c(2023, 1), frequency=12)
rainfall_madurai.timeseries <- ts(rainfall_madurai, start=c(2023, 1), frequency=12)

# Print the time series
print("Rainfall in Chennai : ")
print(rainfall_chennai.timeseries)
print("Rainfall in Madurai : ")
print(rainfall_madurai.timeseries)

# Plot the time series
plot(rainfall_chennai.timeseries, main="Rainfall in Chennai", xlab="Time", ylab="Rainfall")
plot(rainfall_madurai.timeseries, main="Rainfall in Madurai", xlab="Time", ylab="Rainfall")

# Combine the time series
combined.rainfall <- matrix(c(rainfall_chennai,rainfall_madurai), nrow = 12)
rainfall.timeseries <- ts(combined.rainfall,start=c(2023, 1), frequency=12)
print(rainfall.timeseries)
plot(rainfall.timeseries)