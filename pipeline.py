import pandas as pd

class DataPipeline:
    def __init__(self, df: pd.DataFrame):
        self._original = df.copy()
        self._df = df.copy()

    # -------- Pipeline Methods --------
    def select(self, columns):
        self._df = self._df[columns]
        return self

    def dropna(self):
        self._df = self._df.dropna()
        return self

    def filter(self, condition):
        self._df = self._df[condition(self._df)]
        return self

    def apply(self, column, func):
        self._df[column] = self._df[column].apply(func)
        return self

    def reset(self):
        self._df = self._original.copy()
        return self

    def get(self):
        return self._df.copy()

    # -------- Audit Method --------
    def audit(self, verbose=True):
        df = self._df

        report = {}

        report["shape"] = df.shape
        report["dtypes"] = df.dtypes
        report["nulls"] = df.isnull().sum()
        report["duplicates"] = df.duplicated().sum()

        insights = []

        for col, val in report["nulls"].items():
            if val > 0:
                pct = (val / len(df)) * 100
                insights.append(f"[WARNING] Column '{col}' has {pct:.2f}% missing values")

        if report["duplicates"] > 0:
            insights.append(f"[WARNING] Dataset has {report['duplicates']} duplicate rows")

        for col in df.select_dtypes(include="object").columns:
            unique = df[col].nunique()
            if unique > 0.8 * len(df):
                insights.append(f"[NOTICE] Column '{col}' has high cardinality ({unique} unique values)")

        numeric_summary = (
            df.describe().T if len(df.select_dtypes(include="number").columns) > 0 else None
        )

        report["numeric_summary"] = numeric_summary
        report["insights"] = insights

        if verbose:
            print("=== DATA AUDIT ===")
            print(f"Shape: {report['shape']}")

            print("\n--- Data Types ---")
            print(report["dtypes"])

            print("\n--- Null Values ---")
            print(report["nulls"][report["nulls"] > 0] if report["nulls"].sum() > 0 else "No null values")

            print("\n--- Duplicates ---")
            print(report["duplicates"])

            print("\n--- Insights ---")
            print("\n".join(insights) if insights else "No major issues detected")

            if numeric_summary is not None:
                print("\n--- Numeric Summary ---")
                print(numeric_summary)

        return report