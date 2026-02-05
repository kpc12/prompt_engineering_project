import os
from openai import OpenAI
from dotenv import load_dotenv
import pandas as pd

from utils import load_data, get_sample, get_schema
from prompts import sql_prompt, summary_prompt, data_quality_prompt

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_llm(prompt):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return response.choices[0].message.content


def main():
    df = load_data("data/sample_sales.csv")

    print("1. Generate SQL")
    print("2. Summarize Data")
    print("3. Data Quality Check")

    choice = input("Choose option: ")

    sample = get_sample(df)
    schema = get_schema(df)

    if choice == "1":
        question = input("Enter your question: ")
        prompt = sql_prompt(question, schema)
        result = ask_llm(prompt)
        print("\nGenerated SQL:")
        print(result)

    elif choice == "2":
        prompt = summary_prompt(sample)
        result = ask_llm(prompt)
        print("\nSummary:")
        print(result)

    elif choice == "3":
        prompt = data_quality_prompt(sample)
        result = ask_llm(prompt)
        print("\nData Quality Report:")
        print(result)


if __name__ == "__main__":
    main()
