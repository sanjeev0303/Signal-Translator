# Signal Translator

A Python utility for decoding ambiguous dot-dash sequences into all valid letter combinations.

## Overview

When dot-dash encoded messages lack delimiters between characters, multiple valid interpretations exist. This tool uses breadth-first search to discover every possible decoding.

## Signal Encoding

| Symbol | Meaning |
|--------|---------|
| `.` | Short signal (dot) |
| `_` | Long signal (dash) |


## Usage

**From stdin:**
```bash
echo "_.__." | python morse_decoder.py
```

**From file:**
```bash
cat input.txt | python morse_decoder.py
```

**Sample output for `_.__.`:**
```
KN
KTE
NG
NME
NTN
NTTE
TAN
TATE
TEG
TEME
TETN
TETTE
TP
TWE
YE
```

## API

```python
from morse_decoder import find_all_translations

results = find_all_translations("_.__.")
```

**Parameters:**
- `signal_sequence` (str): A string containing only `.` and `_` characters

**Returns:**
- `list[str]`: Alphabetically sorted list of all valid letter sequences

## Testing

```bash
python tests.py
```

## Project Structure

```
morse_code/
├── morse_decoder.py
├── tests.py
├── input.txt
├── output.txt
└── README.md
```

## License

MIT
