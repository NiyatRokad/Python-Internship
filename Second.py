"""
Exploratory Data Analysis (EDA) of the Titanic Dataset.

This script performs a complete EDA workflow on the Titanic dataset,
which is loaded directly from the Seaborn library. The process includes:
1.  Loading the data.
2.  Cleaning the data by handling missing values (imputation) and duplicates.
3.  Generating and printing summary statistics for the cleaned dataset.
4.  Creating a 2x2 grid of visualizations to explore key relationships,
    such as survival rates, age distribution, and fare by class.
5.  Saving the final visualization as a PNG image to the user's
    'Downloads' directory and displaying it on screen.

Dependencies:
- pandas
- seaborn
- matplotlib
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

def load_and_clean_data(dataset_name: str) -> pd.DataFrame:
    """Loads, cleans, and prepares the Titanic dataset."""
    print("--- 1. Loading and Cleaning Data ---")
    df = sns.load_dataset(dataset_name)  
    print(f"Initial dataset loaded with {df.shape[0]} rows.")
    # print("\nInitial Data Info:")
    # df.info()

    df_cleaned = df.copy()

    # Drop columns that are not useful or have too many missing values
    # 'deck' has >75% missing, 'embark_town' is redundant with 'embarked', 'alive' is redundant with 'survived'
    df_cleaned.drop(columns=['deck', 'embark_town', 'alive'], inplace=True)

    # Impute missing 'age' values with the median age
    df_cleaned['age'] = df_cleaned['age'].fillna(df_cleaned['age'].median())

    # Impute missing 'embarked' values with the mode (most common port)
    df_cleaned['embarked'] = df_cleaned['embarked'].fillna(df_cleaned['embarked'].mode()[0])

    print(f"Data after intelligent cleaning: {df_cleaned.shape[0]} rows")

    # Handle duplicates after cleaning
    duplicates_count = df_cleaned.duplicated().sum()
    if duplicates_count > 0:
        print(f"Found and removed {duplicates_count} duplicate rows.")
        df_cleaned.drop_duplicates(inplace=True)
    
    print(f"Final cleaned data has {df_cleaned.shape[0]} rows.")
    return df_cleaned

def create_visualizations(df: pd.DataFrame):
    """Generates and displays visualizations for the dataset."""
    print("\n--- 3. Creating Visualizations ---")
    # Use subplots for a more structured, object-oriented layout   
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Exploratory Analysis of the Titanic Dataset', fontsize=16)

    # Plot 1: Count plot of survival
    sns.countplot(ax=axes[0, 0], x='survived', data=df, hue='survived', palette='viridis', legend=False)  
    axes[0, 0].set_title('Survival Count (0 = No, 1 = Yes)')
    axes[0, 0].set_xticks([0, 1])  # Explicitly set the ticks
    axes[0, 0].set_xticklabels(['Did not Survive', 'Survived'])
    axes[0, 0].set_xlabel('')
    axes[0, 0].set_ylabel('Number of Passengers')

    # Plot 2: Histogram of age
    sns.histplot(ax=axes[0, 1], data=df, x='age', bins=20, kde=True, color='skyblue')
    axes[0, 1].set_title('Age Distribution of Passengers')
    axes[0, 1].set_xlabel('Age')
    axes[0, 1].set_ylabel('Frequency')

    # Plot 3: Boxplot of fare by class
    sns.boxplot(ax=axes[1, 0], x='pclass', y='fare', data=df, hue='pclass', palette='pastel', legend=False)
    axes[1, 0].set_title('Fare Distribution by Passenger Class')
    axes[1, 0].set_xlabel('Passenger Class')
    axes[1, 0].set_ylabel('Fare')

    # Plot 4: Bar plot of survival by sex
    sns.barplot(ax=axes[1, 1], x='sex', y='survived', data=df, hue='sex', palette='plasma', legend=False)
    axes[1, 1].set_title('Survival Rate by Sex')
    axes[1, 1].set_xlabel('Sex')
    axes[1, 1].set_ylabel('Survival Rate')

    # Adjust layout and display the plots
    plt.tight_layout(rect=[0, 0.03, 1, 0.95]) # Make room for suptitle

    # --- Automatically save the figure to the Downloads directory ---
    try:
        # Find the user's Downloads directory in a cross-platform way
        downloads_dir = Path.home() / "Downloads"
        downloads_dir.mkdir(exist_ok=True)  # Ensure the directory exists
        save_path = downloads_dir / "titanic_analysis_plots.png"

        # Save the figure with high resolution
        fig.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n📈 Plot saved to: {save_path}")
    except Exception as e:
        print(f"\nCould not save the file. Error: {e}")
        
    plt.show()

def main():
    """Main function to run the EDA workflow."""
    # 1. Load and clean the data
    df_cleaned = load_and_clean_data('titanic')

    # 2. Display summary statistics
    print("\n--- 2. Summary Statistics of Cleaned Data ---")    
    print(df_cleaned.describe(include='all'))

    # 3. Create and show visualizations
    create_visualizations(df_cleaned)

if __name__ == "__main__":
    main()