# Define the possible outcomes of rolling a single die
single_die_outcomes <- 1:6

# Calculate the probability for each outcome of a single die
single_die_probabilities <- rep(1/6, 6)

# Plot PDF for rolling a single die
barplot(single_die_probabilities, names.arg = single_die_outcomes, col = "green", main = "PDF of
Rolling a Single Die", xlab = "Outcome", ylab = "Probability")

# Define the possible outcomes of rolling two dice
two_dice_outcomes <- 2:12

# Calculate the probability for each outcome of rolling two dice
two_dice_probabilities <- table(outer(1:6, 1:6, "+")) / 36

# Calculate the cumulative probabilities for rolling two dice
two_dice_cumulative <- cumsum(two_dice_probabilities)

# Plot PDF for rolling two dice
barplot(two_dice_probabilities, names.arg = two_dice_outcomes, col = "blue", main = "PDF of Rolling
Two Dice", xlab = "Sum of Dice", ylab = "Probability")

# Plot CDF for rolling two dice
plot(two_dice_outcomes, two_dice_cumulative, type = "o", col = "red", main = "CDF of Rolling Two
Dice", xlab = "Sum of Dice", ylab = "Cumulative Probability")