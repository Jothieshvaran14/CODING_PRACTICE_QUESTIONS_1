# Reading a CSV file from a different directory
data <- read.csv("/path/to/your/directory/your_file_name.csv")

# View the first few rows of the dataframe to verify
head(data)
# Subset dataframe based on conditions
subset_data <- data[data$Occupation == "IT" & data$Age > 28, ]

# Display the subsetted dataframe
print(subset_data)
# Read the Excel file into a dataframe
# Replace "path_to_file.xlsx" with the path to your Excel file

data <- read_excel("path_to_file.xlsx",sheetIndex=1)

# View the first few rows of the dataframe to verify
print(data)
