import pandas as pd

# Aggregate Functions = Reduces a set of values into a single summary value
#                       Used to summarize and analyze data
#                       Often used with the groupby() function

df = pd.read_csv("data.csv")



# WHOLE DATAFRAME

# Cannot use mean() function on any columns that are not numeric, such as Name

# Find the mean of any columns that are numeric. Do this by passing in the numeric_only keyword argument
# print(df.mean(numeric_only=True))

# Find sum of all numeric columns
# print(df.sum(numeric_only=True))

# Find the minimum number of each column
# print(df.min(numeric_only=True))


# Find the maximum number of each column
# print(df.max(numeric_only=True))

# With the count function we don't need to pass in a keyword argument,
# We are counting number of values in each column
# Count won't include any null values
# print(df.count())


# SINGLE COLUMN: Select your dataframe,
# Then select the column using the subscript operator

# Find the average Height
# print(df["Height"].mean())

# Find the sum of all the heights
# print(df["Height"].sum())

# Find minimum height
# print(df["Height"].min())

# Find maximum height
# print(df["Height"].max())

# print(df["Height"].count())


# GROUP BY: Arrange dataframe into different groups
group = df.groupby("Type1")

# What is the average height for each group. We are grouping by column Type1
# print(group["Height"].mean())

# Find the sum/ combined height of each pokemon type grouped by their Type1
# print(group["Height"].sum())

# Find the minimum height of each pokemon type grouped by their Type1
# print(group["Height"].min())

# Find the maximum height of each pokemon type grouped by their Type1
# print(group["Height"].max())

# Find the total number of each Pokemon with the same Type1
print(group["Height"].count())