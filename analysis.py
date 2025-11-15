# cord19_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# 1. Load the data
df = pd.read_csv("metadata.csv")

# 2. Basic exploration
print("Dataset shape:", df.shape)
print(df.info())
print(df.head())

# 3. Data cleaning
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['abstract'] = df['abstract'].fillna("")
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))

# Drop columns with >50% missing data
missing_threshold = 0.5
df_cleaned = df.loc[:, df.isnull().mean() < missing_threshold]

# 4. Analysis and visualizations

# Publications per year
year_counts = df_cleaned['year'].value_counts().sort_index()
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values, color='skyblue')
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.show()

# Top 10 journals
top_journals = df_cleaned['journal'].value_counts().head(10)
plt.figure(figsize=(10,6))
top_journals.plot(kind='bar', color='orange')
plt.title('Top 10 Journals')
plt.ylabel('Number of Papers')
plt.xticks(rotation=45)
plt.show()

# Word cloud of titles
all_titles = " ".join(df_cleaned['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
plt.figure(figsize=(15,7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Titles')
plt.show()
