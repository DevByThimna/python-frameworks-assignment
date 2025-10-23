# Python Frameworks Assignment – CORD-19 Metadata Analysis

## Dataset
- Name: COVID-19 Open Research Dataset (CORD-19)  
- Source: Allen Institute for AI / Kaggle  
  https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge  
- Description: A corpus of research papers on COVID-19 and related coronaviruses, with metadata (e.g., title, authors, DOI, journal, publication date).  

## Analysis Steps
1. Loaded `metadata.csv` into a pandas DataFrame.  
2. Explored data: first few rows, data types, shape, summary statistics.  
3. Checked missing values (counts & percentages).  
4. Selected important columns (`cord_uid`, `title`, `abstract`, `authors`, `doi`, `journal`, `publish_time`, `source_x`).  
5. Dropped columns with more than 50% missing values.  
6. Filled missing entries in important columns with “Unknown”.  
7. Converted `publish_time` to datetime and filtered out rows with unknown title.  
8. Saved cleaned dataset as `metadata_cleaned.csv`.  
9. (Optional) Created visualizations: top 10 sources of papers; number of papers by year.

## Libraries Used
- pandas  
- matplotlib  

## Usage
- Run the Python script: `python data_analysis.py`  
- The cleaned dataset will be saved to `metadata_cleaned.csv`.  
- Visualizations will display if executed (make sure GUI or notebook environment supports display).  

## Repository Structure
- `data_analysis.py` – main analysis script  
- `metadata.csv` – original dataset (not always included if large)  
- `metadata_cleaned.csv` – output cleaned dataset  
- `README.md` – this description  

## Insights
- The dataset provides valuable bibliographic information about COVID-19 research.  
- Data cleaning is essential due to missing values and inconsistent dates.  
- The cleaned dataset becomes more suitable for downstream tasks (e.g., visualization, modelling).

## License & Citation
Please refer to the CORD-19 dataset license and citation guidelines. For example, Wang et al., “CORD-19: The Covid-19 Open Research Dataset”, arXiv (2020).  
