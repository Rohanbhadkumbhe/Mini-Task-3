import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("Students Social Media Addiction.csv")

sns.set(style="whitegrid", palette="muted")

# 1. Histogram of Age
plt.figure(figsize=(6,4))
sns.histplot(df['Age'], kde=True)
plt.title("Age Distribution")
plt.show()

# 2. Countplot of Gender
plt.figure(figsize=(6,4))
sns.countplot(x="Gender", data=df)
plt.title("Gender Count")
plt.show()

# 3. Boxplot: Daily Usage vs Gender
plt.figure(figsize=(6,4))
sns.boxplot(x="Gender", y="Avg_Daily_Usage_Hours", data=df)
plt.title("Daily Usage by Gender")
plt.show()

# 4. Scatterplot: Age vs Daily Usage
plt.figure(figsize=(6,4))
sns.scatterplot(x="Age", y="Avg_Daily_Usage_Hours", hue="Gender", data=df)
plt.title("Age vs Daily Usage Hours")
plt.show()

# 5. Barplot: Academic Level vs Avg Usage
plt.figure(figsize=(6,4))
sns.barplot(x="Academic_Level", y="Avg_Daily_Usage_Hours", data=df)
plt.title("Avg Usage by Academic Level")
plt.xticks(rotation=45)
plt.show()

# 6. Violin plot: Addicted Score vs Gender
plt.figure(figsize=(6,4))
sns.violinplot(x="Gender", y="Addicted_Score", data=df)
plt.title("Addicted Score by Gender")
plt.show()

# 7. Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 8. KDE Plot of Sleep Hours
plt.figure(figsize=(6,4))
sns.kdeplot(df['Sleep_Hours_Per_Night'], shade=True)
plt.title("Sleep Hours Distribution (KDE)")
plt.show()

