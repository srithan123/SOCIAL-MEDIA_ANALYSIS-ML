import pandas as pd
import random

rows = []

for _ in range(1200):  # 🔥 generates 1200 rows

    age = random.randint(18, 50)

    # Age Group
    if age <= 25:
        age_group = "18-25"
    elif age <= 35:
        age_group = "26-35"
    else:
        age_group = "36+"

    # Platform usage (realistic patterns)
    if age_group == "18-25":
        facebook = random.randint(4, 7)
        youtube = random.randint(2, 4)
        instagram = random.randint(2, 5)
        influenced = 1
    elif age_group == "26-35":
        facebook = random.randint(2, 5)
        youtube = random.randint(3, 6)
        instagram = random.randint(3, 5)
        influenced = random.choice([0, 1])
    else:
        facebook = random.randint(1, 3)
        youtube = random.randint(1, 3)
        instagram = random.randint(4, 7)
        influenced = random.choice([0, 1])

    rows.append([age, influenced, facebook, youtube, instagram, age_group])

# Create DataFrame
df = pd.DataFrame(rows, columns=[
    "Age", "Influenced", "Facebook", "YouTube", "Instagram", "AgeGroup"
])

# Save CSV
df.to_csv("dataset.csv", index=False)

print("✅ Dataset generated successfully with 1200 rows!")