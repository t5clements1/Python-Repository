# A CSV file (car_data.csv) has been provided which contains information about different cars
# manufactured between 1970 and 1982. Write a python program that:
# 1. Reads the csv file into a Pandas DataFrame object. Print the shape of that dataframe.
# 2. Print the names of the japanese cars having v6 engines
# 3. Print the car names for which the horsepower data is missing.
# 4. Print the number of cars having mpg >= 20.
# 5. Print the name of the car which have the highest mpg.
# 6. Print the maximum, minimum, and average of the car weights.
# 7. Drop the rows from the dataframe which have any missing value. Print the shape of the
# resulting dataframe.
# 8. Create a plot with two subplots: the first one showing mpg vs. weight, and the second one
# showing mpg vs. displacement.


# Output and format:
# If your implementation is correct, the output should be aligned with the following results1. Shape of the dataframe: (398, 9)
# 2. Japanese v6 cars: ['toyota mark ii', 'toyota mark ii', 'datsun 810',
# 'datsun 280-zx', 'toyota cressida', 'datsun 810 maxima']
# 3. Cars with missing horsepower data: ['ford pinto', 'ford maverick',
# 'renault lecar deluxe', 'ford mustang cobra', 'renault 18i', 'amc
# concord dl']
# 4. Number of cars having mpg >= 20: 247
# 5. Most fuel efficient car: ['mazda glc']
# 6. minimum weight: 1613, maximum weight: 5140, average weight: 2970.42
# 7. Shape after removing the missing values: (392, 9)
# 8. The corresponding plot should be displayed.
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the CSV file into a Pandas DataFrame object
df = pd.read_csv('car_data.csv')

# Print the shape of the DataFrame
print("Shape of the DataFrame:", df.shape)

# 2. Print the names of the Japanese cars having V6 engines
japanese_v6_cars = df[(df['origin'] == 'japan') & (df['cylinders'] == 6)]['name'].tolist()
print("Japanese cars with V6 engines:", japanese_v6_cars)

# 3. Print the car names for which the horsepower data is missing
missing_horsepower_cars = df[df['horsepower'].isnull()]['name'].tolist()
print("Cars with missing horsepower data:", missing_horsepower_cars)

# 4. Print the number of cars having mpg >= 20
num_cars_mpg_ge_20 = df[df['mpg'] >= 20]['name'].count()
print("Number of cars having mpg >= 20:", num_cars_mpg_ge_20)

# 5. Print the name of the car which has the highest mpg
most_fuel_efficient_car = df.loc[df['mpg'].idxmax(), 'name']
print("Most fuel efficient car:", f"['{most_fuel_efficient_car}']")

# 6. Print the maximum, minimum, and average of the car weights
max_weight = df['weight'].max()
min_weight = df['weight'].min()
avg_weight = df['weight'].mean()
print(f'minimum weight: {min_weight}, maximum weight: {max_weight}, average weight: {avg_weight:.2f}')

# 7. Drop the rows from the DataFrame which have any missing value
df.dropna(inplace=True)

# Print the shape of the resulting DataFrame
print("Shape after removing the missing values: ", df.shape)

# 8. Create a plot with two subplots: the first one showing mpg vs. weight, and the
# second one showing mpg vs. displacement
fig, axs = plt.subplots(2)

# Plot mpg vs. weight
axs[0].scatter(df['weight'], df['mpg'])
axs[0].set_xlabel('Weight')
axs[0].set_ylabel('MPG')
axs[0].set_title('MPG vs. Weight')

# Plot mpg vs. displacement
axs[1].scatter(df['displacement'], df['mpg'])
axs[1].set_xlabel('Displacement')
axs[1].set_ylabel('MPG')
axs[1].set_title('MPG vs. Displacement')

# Adjust the layout of the subplots
fig.tight_layout()

# Show the plot
plt.show()















































