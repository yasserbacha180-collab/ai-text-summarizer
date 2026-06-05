# AI Text Summarizer
# Uses OpenAI GPT API to summarize any text

import urllib.request
import urllib.error
import json

API_KEY = "your_openai_api_key_here"  # Get your key at https://platform.openai.com
API_URL = "https://api.openai.com/v1/chat/completions"

def summarize(text, length="medium"):
    length_map = {
        "short": "in 1-2 sentences",
        "medium": "in 3-5 sentences",
        "long": "in a detailed paragraph"
    }
    instruction = length_map.get(length, "in 3-5 sentences")

    payload = json.dumps({
        "model": "gpt-3.5-turbo",
        "messages": [
            {
                "role": "system",
                "content": f"You are a helpful assistant that summarizes text {instruction}. Be clear and concise."
            },
            {
                "role": "user",
                "content": f"Please summarize the following text:\n\n{text}"
            }
        ],
        "max_tokens": 300,
        "temperature": 0.5
    }).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
    )

    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            return result["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        print(f"API Error {e.code}: {error_body}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    print("=" * 50)
    print("        AI Text Summarizer (GPT-powered)")
    print("=" * 50)

    print("\nSummary length options: short / medium / long")
    length = input("Choose length (default: medium): ").strip().lower() or "medium"
    if length not in ["short", "medium", "long"]:
        length = "medium"

    print("\nPaste your text below. When done, type 'END' on a new line and press Enter:\n")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    text = "\n".join(lines).strip()

    if not text:
        print("No text provided.")
        return

    print("\nSummarizing...")
    summary = summarize(text, length)

    if summary:
        print("\n" + "=" * 50)
        print("             SUMMARY")
        print("=" * 50)
        print(summary)
        print("=" * 50)

        save = input("\nSave summary to file? (y/n): ").strip().lower()
        if save == "y":
            with open("summary_output.txt", "w") as f:
                f.write("ORIGINAL TEXT:\n")
                f.write(text + "\n\n")
                f.write("SUMMARY:\n")
                f.write(summary + "\n")
            print("Saved to summary_output.txt")

if __name__ == "__main__":
    main()
