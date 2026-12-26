"""Reproduce the MagiLamp Tokenomics text-only exercise.
Python 3.12, pip install tiktoken==0.14.0
Run python count_tokens.py in a folder containing token-counts.csv.
If needed, tiktoken downloads its public dictionaries on first use.
The strings are counted locally. No model requests or API keys.
"""
import csv
from importlib.metadata import version
from pathlib import Path
import tiktoken

def main():
    path = Path(__file__).with_name('token-counts.csv')
    print("tiktoken", version('tiktoken'))
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        encoders = {name: tiktoken.get_encoding(name)
                    for name in ('r50k_base', 'cl100k_base', 'o200k_base')}
        for row in reader:
            text = row["text"]
            counts = {k: len(enc.encode_ordinary(text)) for k, enc in encoders.items()}
            print(row["language"], counts)
            if any(int(row[k]) != v for k, v in counts.items()):
                raise ValueError("Counts differ for " + row["language"])

if __name__ == "__main__":
    main()
