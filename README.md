# Global Minimum Wage Survival Index

**Evaluating whether minimum wages cover the cost of living across countries**

🔗 **Live Dashboard:**  
https://global-wage-survival.streamlit.app/ 


## Project Overview

The **Global Minimum Wage Survival Index** is a data analysis capstone project that evaluates whether statutory minimum wages are sufficient to meet basic living costs across countries.

The project introduces a **Survival Index**, a standardized metric that compares **monthly minimum wages** to **estimated monthly cost of living**, enabling meaningful cross-country and regional comparisons.

The analysis combines data cleaning, normalization, exploratory data analysis (EDA), and an interactive **Streamlit dashboard** to support policy-oriented insights and global affordability assessment.


## Survival Index Definition

The **Survival Index** is calculated as:
 ```text
Survival Index = Monthly Minimum Wage (USD)
                ----------------------------
                Estimated Monthly Cost of Living (USD)

 ```

### Interpretation

| Survival Index | Meaning |
|---------------|--------|
| `< 1.0` | Minimum wage does not cover basic living costs |
| `1.0 – 1.5` | Barely livable |
| `1.5 – 2.5` | Moderately livable |
| `> 2.5` | Relatively comfortable |

This index provides an intuitive way to assess wage adequacy across different economic contexts.


## Data Sources

- **Minimum Wage Data**
  - Wikipedia: *List of countries by minimum wage*
- **Cost of Living Data**
  - Numbeo: *Cost of Living Index by Country*
- **Geographic Mapping**
  - `pycountry` for ISO-3 country codes

All wage values are standardized to **USD** to ensure comparability.



## Key Features

### Interactive Streamlit Dashboard

- Global **bubble map**  
  *(bubble size represents Survival Index magnitude)*
- Survival Index distribution
- Countries grouped by survival category
- Minimum wage vs. cost of living scatter plot
- Survival Index by continent (box plot)
- Automatically generated insights based on filters
- Country-level narrative insights


### Filters & Controls

- Continent (with “All” option)
- Survival category
- Survival Index range
- Monthly minimum wage range (USD)
- Estimated monthly cost of living range (USD)


### Design & Accessibility

- Custom **professional Streamlit theme**
- Built-in **Light / Dark mode toggle**
- Colorblind-safe Plotly color palettes
- Clear axis labels and descriptive tooltips
- High-contrast, accessibility-aware design


## Auto Insights

The dashboard dynamically generates insights such as:

- Share of countries with **unlivable minimum wages**
- Best- and worst-performing countries by Survival Index
- Regional affordability patterns
- Country-specific affordability summaries

These insights update automatically based on user-selected filters.


## Tech Stack

- **Python**
- **Pandas** – data processing and feature engineering
- **Plotly** – interactive visualizations
- **Streamlit** – dashboard framework
- **Git & GitHub** – version control
- **Streamlit Community Cloud** – cloud deployment


## Project Structure
 ```text
minimum-wage-survival-index/
├── survival_index_dashboard.py   # Streamlit application
├── survival_index_final.csv      # Cleaned and processed dataset
├── requirements.txt              # Python dependencies
├── .streamlit/
│   └── config.toml               # Custom professional theme
└── README.md
```


## Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/fasibor/minimum-wage-survival-index.git
   cd minimum-wage-survival-index

2. Install dependencies:
   pip install -r requirements.txt
3. Run the App
   streamlit run survival_index_dashboard.py

# Deployment

The application is deployed using Streamlit Community Cloud and is directly connected to this GitHub repository.

Any updates pushed to the main branch automatically trigger redeployment.

## Author

**Felix Asibor**  
Personal Capstone Project – Data Analysis  

**Focus Areas**
- Economic indicators
- Wage affordability
- Global and regional comparisons

## License

This project is intended for educational and portfolio purposes.

All datasets used are publicly available and credited above.

