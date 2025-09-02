from openai import OpenAI
import pandas as pd

client = OpenAI()

# Example baseline for context
BASELINE = {
    'latency': {'min': 0, 'max': 22},           # ms
    'bandwidth': {'min': 99, 'max': 105},       # Mbps
    'packet_loss': {'min': 0, 'max': 0.2}       # percent
}

SCHEMA = "Table: network_performance; Columns: id, timestamp, latency, bandwidth, packet_loss. Baseline: latency 0-22 ms, bandwidth 99-105 Mbps, packet_loss 0-0.2%."

def analyze_with_openai(df: pd.DataFrame, prompt: str, schema: str = SCHEMA, baseline: dict = BASELINE) -> str:
    # Prepare data summary for context
    data_summary = df.to_dict(orient='records')
    # Compose system message
    system_message = (
        f"You are a network analysis expert. Given the following schema and baseline: {schema} "
        "Compare the provided data with the baseline and answer the user's prompt. "
        "If any metric is outside the baseline, specify which rows and metrics are abnormal. "
        "Otherwise, state that all data is normal."
    )
    # Compose user message
    user_message = f"Prompt: {prompt}\nData: {data_summary}"
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message}
        ],
        max_tokens=300
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    # Example usage
    import sys
    import os
    # Load DataFrame from CSV or other source
    df = pd.read_csv(os.path.join(os.path.dirname(__file__), '../network_performance.csv'))
    prompt = "Are there any abnormal values in the data? List details."
    result = analyze_with_openai(df, prompt)
    print(result)
