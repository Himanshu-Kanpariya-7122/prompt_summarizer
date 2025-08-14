from openai import OpenAI

from dotenv import load_dotenv
load_dotenv()

import os
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
import argparse
from prompts import basic_prompt, few_shot_prompt


def call_openai(prompt, temperature=0.7, max_tokens=300):
    try:
        response = client.chat.completions.create(model="gpt-3.5-turbo",
        temperature=temperature,
        max_tokens=max_tokens,
        messages=[
            {"role": "system", "content": "You are a helpful summarizer."},
            {"role": "user", "content": prompt}
        ])
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Summarize a news article using GPT.")
    parser.add_argument("file", help="Path to the news article (text file)")
    parser.add_argument("--temp", type=float, default=0.7, help="Temperature for creativity")
    parser.add_argument("--tokens", type=int, default=300, help="Max tokens in summary")
    parser.add_argument("--format", choices=["bullet", "paragraph"], default="paragraph", help="Summary format")
    parser.add_argument("--fewshot", action="store_true", help="Use few-shot prompting")

    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8") as f:
        content = f.read()

    if args.fewshot:
        prompt = few_shot_prompt(content, args.format)
    else:
        prompt = basic_prompt(content, args.format)

    print("\n📝 Summary:\n")
    summary = call_openai(prompt, args.temp, args.tokens)
    print(summary)

if __name__ == "__main__":
    main()
