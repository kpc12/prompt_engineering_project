def sql_prompt(user_question, table_schema):
    return f"""
You are a senior data analyst.

Table schema:
{table_schema}

Convert the following question into a SQL query.
Return only the SQL query.

Question:
{user_question}
"""


def summary_prompt(data_sample):
    return f"""
You are a data analyst.

Summarize the dataset below in simple business language.

Dataset:
{data_sample}
"""


def data_quality_prompt(data_sample):
    return f"""
You are a data quality engineer.

Analyze the dataset and identify:
1. Missing values
2. Outliers
3. Duplicate records
4. Suspicious patterns

Dataset:
{data_sample}
"""
