import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Amazon Sales Dashboard", layout="wide")
st.title("Amazon Sales Dashboard")


@st.cache_data
def load_data(path: str = "amazon_sales_dataset.csv") -> pd.DataFrame:
	df = pd.read_csv(path)
	return df


def show_overview(df: pd.DataFrame):
	st.header("Dataset preview")
	st.dataframe(df.head())
	st.write("Shape:", df.shape)
	st.subheader("Basic statistics")
	st.dataframe(df.describe(include='all').transpose())


def plot_distribution(df: pd.DataFrame, col: str):
	fig, ax = plt.subplots()
	sns.histplot(df[col].dropna(), kde=True, ax=ax)
	ax.set_title(f"Distribution of {col}")
	st.pyplot(fig)


def plot_count(df: pd.DataFrame, col: str):
	fig, ax = plt.subplots()
	order = df[col].value_counts().index
	sns.countplot(y=col, data=df, order=order[:20], ax=ax)
	ax.set_title(f"Counts by {col} (top 20)")
	st.pyplot(fig)


def plot_scatter(df: pd.DataFrame, x: str, y: str):
	fig, ax = plt.subplots()
	sns.scatterplot(x=x, y=y, data=df.sample(min(len(df), 5000)), ax=ax)
	ax.set_title(f"{y} vs {x}")
	st.pyplot(fig)


def plot_correlation(df: pd.DataFrame):
	nums = df.select_dtypes(include=[np.number])
	if nums.shape[1] < 2:
		st.info("Not enough numeric columns for correlation heatmap.")
		return
	corr = nums.corr()
	fig, ax = plt.subplots(figsize=(8, 6))
	sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
	ax.set_title("Correlation matrix")
	st.pyplot(fig)


def main():
	try:
		df = load_data()
	except Exception as e:
		st.error(f"Failed to load dataset: {e}")
		return

	show_overview(df)

	st.sidebar.header("Visualization Controls")
	viz = st.sidebar.selectbox("Choose visualization", ["Distribution", "Count by Column", "Scatter", "Correlation Heatmap"]) 

	numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
	categorical_cols = df.select_dtypes(include=[object, 'category']).columns.tolist()

	if viz == "Distribution":
		if not numeric_cols:
			st.info("No numeric columns available for distribution plots.")
		else:
			col = st.sidebar.selectbox("Numeric column", numeric_cols)
			plot_distribution(df, col)

	elif viz == "Count by Column":
		if not categorical_cols:
			st.info("No categorical columns available for count plots.")
		else:
			col = st.sidebar.selectbox("Categorical column", categorical_cols)
			plot_count(df, col)

	elif viz == "Scatter":
		if len(numeric_cols) < 2:
			st.info("Need at least two numeric columns for scatter plot.")
		else:
			x = st.sidebar.selectbox("X axis", numeric_cols, index=0)
			y = st.sidebar.selectbox("Y axis", numeric_cols, index=1)
			plot_scatter(df, x, y)

	elif viz == "Correlation Heatmap":
		plot_correlation(df)

	st.sidebar.markdown("---")
	st.sidebar.subheader("Data operations")
	if st.sidebar.button("Show missing values summary"):
		miss = df.isna().sum()
		st.write(miss[miss > 0].sort_values(ascending=False))

	if st.sidebar.button("Download filtered CSV"):
		csv = df.to_csv(index=False).encode('utf-8')
		st.download_button("Download CSV", data=csv, file_name="amazon_sales_dataset_export.csv", mime='text/csv')


if __name__ == "__main__":
	main()

