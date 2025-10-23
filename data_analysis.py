# data_analysis.py
"""
Analysis and cleaning of the CORD-19 metadata dataset.
Dataset: COVID-19 Open Research Dataset (CORD-19)
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # 1. Load dataset
    df = pd.read_csv('metadata.csv', low_memory=False)
    print("Loaded dataset with shape:", df.shape)
    
    # 2. Display first rows
    print("\nFirst 5 rows:")
    print(df.head())
    
    # 3. Info and types
    print("\nDataFrame info:")
    print(df.info())
    
    print("\nData types:")
    print(df.dtypes)
    
    # 4. Basic stats
    print("\nSummary statistics (all columns):")
    print(df.describe(include='all'))
    
    # 5. Dimensions
    print("\nDataset dimensions (rows, columns):", df.shape)
    
    # 6. Missing values
    missing_counts = df.isnull().sum().sort_values(ascending=False)
    print("\nMissing values per column:")
    print(missing_counts)
    
    missing_pct = df.isnull().mean().sort_values(ascending=False)
    print("\nPercentage missing values per column:")
    print(missing_pct)
    
    # 7. Choose important columns
    important_cols = ['cord_uid','title','abstract','authors','doi','journal','publish_time','source_x']
    print("\nMissing in important columns:")
    print(df[important_cols].isnull().sum())
    
    # 8. Drop columns with >50% missing
    threshold = 0.5 * len(df)
    cols_to_drop = missing_counts[missing_counts > threshold].index.tolist()
    print("\nColumns to drop (more than 50% missing):", cols_to_drop)
    df_clean = df.drop(columns=cols_to_drop)
    
    # 9. Fill missing values in important columns
    for col in important_cols:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].fillna('Unknown')
    
    # 10. Convert publish_time to datetime
    if 'publish_time' in df_clean.columns:
        df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
    
    # Optionally drop rows with unknown title
    if 'title' in df_clean.columns:
        df_clean = df_clean[df_clean['title'] != 'Unknown']
    
    print("\nAfter cleaning shape:", df_clean.shape)
    
    # 11. Save cleaned dataset
    out_file = 'metadata_cleaned.csv'
    df_clean.to_csv(out_file, index=False)
    print("Saved cleaned dataset to:", out_file)
    
    # 12. Optional visualization (uncomment if allowed)
    # Top 10 sources
    if 'source_x' in df_clean.columns:
        top_sources = df_clean['source_x'].value_counts().head(10)
        top_sources.plot(kind='bar')
        plt.title('Top 10 Sources of Papers')
        plt.xlabel('Source')
        plt.ylabel('Count')
        plt.tight_layout()
        plt.show()
    
    # Papers by year
    if 'publish_time' in df_clean.columns:
        df_clean['year'] = df_clean['publish_time'].dt.year
        year_counts = df_clean['year'].value_counts().sort_index()
        year_counts.plot(kind='line')
        plt.title('Number of Papers by Year')
        plt.xlabel('Year')
        plt.ylabel('Count')
        plt.tight_layout()
        plt.show()

if __name__ == '__main__':
    main()
