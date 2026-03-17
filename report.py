import pandas as pd
import os
import matplotlib.pyplot as plt

folder = "data_files"
all_data = []

# read all CSV files
for file in os.listdir(folder):
    if file.endswith(".csv"):
        file_path = os.path.join(folder, file)
        df = pd.read_csv(file_path)
        all_data.append(df)

# combine data
combined_data = pd.concat(all_data, ignore_index=True)

# analysis
average_calories = combined_data["calories"].mean()
max_protein_food = combined_data.loc[combined_data["protein"].idxmax()]

# filter
high_calories = combined_data[combined_data["calories"] > 100]

# save reports
combined_data.to_csv("combined_report.csv", index=False)
high_calories.to_csv("high_calorie_report.csv", index=False)

# create chart
plt.bar(combined_data["food"], combined_data["calories"])
plt.title("Calories per Food")
plt.xlabel("Food")
plt.ylabel("Calories")
plt.savefig("calories_chart.png")

# output
print("=== FINAL NUTRITION REPORT ===")
print(f"Average Calories: {average_calories}")

print("\nHighest Protein Food:")
print(max_protein_food)

print("\nHigh Calorie Foods:")
print(high_calories)

print("\nReports and chart created successfully!")