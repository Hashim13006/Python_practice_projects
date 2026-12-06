# text-stats

Command-line tool that reports word statistics for a text file:
total words, unique words, average word length and the most common words.

## Run

From inside this folder:

```
python text_stats.py sample.txt
```

It asks how many top words to show. Press Enter to use the default of 5.

Example output for `sample.txt`:

```
Total words: 31
Unique words: 18
Average word length: 3.74
Top words:
  the: 7
  fox: 4
  quick: 3
  dog: 2
  is: 2
```

## Test

```
pip install -r ../requirements.txt
python -m pytest -q
```

## Known limits

- Punctuation is deleted, so "abc,abc" counts as one word and "it's" becomes "its".
- Only plain text files are supported.