bayes_thorem <- function(pa, pb, pb_given_pa ){
  pa_given_pb <- (pb_given_pa * pa)/pb
  return (pa_given_pb)
}
Probability_a <- 0.2
Probability_b<- 0.4
Probability_a_given_b <- 0.6
Probability_b_given_a <- bayes_thorem(0.2,0.4,0.6)
print(Probability_b_given_a)







########### PGM 1 #################

# Given probabilities
prob_studied <- 0.75
prob_not_studied <- 1 - prob_studied
prob_pass_given_studied <- 0.9
prob_pass_given_not_studied <- 0.2

# Total probability of passing the exam
prob_pass <- (prob_pass_given_studied * prob_studied) + (prob_pass_given_not_studied * prob_not_studied)

# Applying Bayes' Theorem to find the probability of having studied given that the student passed
prob_studied_given_pass <- (prob_pass_given_studied * prob_studied) / prob_pass

# Print the result
prob_studied_given_pass



################## PGM 2 ###########################


# Given probabilities
prob_B1 <- 1/3
prob_B2 <- 2/3

# Probability of drawing two defective bulbs given they are from Box 1
prob_D_given_B1 <- choose(100, 2) / choose(1000, 2)

# Probability of drawing two defective bulbs given they are from Box 2
prob_D_given_B2 <- choose(100, 2) / choose(2000, 2)

# Total probability of drawing two defective bulbs
prob_D <- (prob_D_given_B1 * prob_B1) + (prob_D_given_B2 * prob_B2)

# Applying Bayes' Theorem to find the probability of being from Box 1 given two defective bulbs
prob_B1_given_D <- (prob_D_given_B1 * prob_B1) / prob_D

# Print the result
prob_B1_given_D

