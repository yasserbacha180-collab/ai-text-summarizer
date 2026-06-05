# AI Text Summarizer

A Python terminal app that uses the OpenAI GPT API to summarize any text. Paste an article, a paragraph, or any content — get a clean summary in seconds.

## Features

- Summarize any text using GPT-3.5-turbo
- Choose summary length: short, medium or long
- Option to save the summary to a file
- Simple terminal interface
- No external libraries needed (uses urllib)

## Setup

1. Get a free API key at [platform.openai.com](https://platform.openai.com)
2. Open `summarizer.py` and replace `your_openai_api_key_here` with your key
3. Run the script:

```bash
python summarizer.py
```

## Example

```
=============================================
        AI Text Summarizer (GPT-powered)
=============================================

Choose length (default: medium): short

Paste your text below. Type 'END' when done:

Artificial intelligence is transforming every industry...
END

Summarizing...

=============================================
             SUMMARY
=============================================
AI is rapidly changing industries by automating tasks and
enabling smarter decision-making across sectors.
=============================================
```

## Technologies Used

- Python 3
- OpenAI GPT-3.5-turbo API
- `urllib` and `json` (standard library)

## Author

**yasserbacha** — Computer Science Student
