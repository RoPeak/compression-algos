# Compression-Algos

A Python implementation of the **Lempel-Ziv-Welch (LZW)** compression algorithm. This project demonstrates lossless data compression by building a dynamic dictionary of patterns found in the input data.

## Overview

LZW is a universal lossless data compression algorithm created by Abraham Lempel, Jacob Ziv, and Terry Welch. It works by replacing repeated occurrences of data with references to a dictionary of patterns, achieving compression without losing any information.

## Features

-  **Lossless compression** - Perfect reconstruction of original data
-  **Dictionary-based encoding** - Builds patterns dynamically
-  **Verification system** - Automatically validates compression integrity
-  **Multiple file support** - Batch process files from Resource directory
-  **Pure Python** - No external dependencies required

## How LZW Works

### Encoding Process
1. Initialize dictionary with all single-character strings (0-255)
2. Find the longest string in the dictionary that matches the current input
3. Output the dictionary index for that string
4. Add the concatenation of that string + next character to the dictionary
5. Repeat until all input is processed

### Decoding Process
1. Initialize the same dictionary
2. Read each code from the compressed data
3. Output the string for that code
4. Update the dictionary based on previous and current strings
5. Repeat until all codes are processed

## Project Structure

```
Compression-Algos/
├── Python/
│   └── LZW.py           # Main implementation
├── Resource/            # Input files for compression
│   ├── example1.txt
│   ├── example2.txt
│   └── ...
├── Output/              # Compressed output files (generated)
├── requirements.txt     # Python dependencies
└── README.md
```

## Requirements

- Python 3.6 or higher
- No external libraries required

Install dependencies with:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

1. Place your text files in the `Resource/` directory
2. Run the compression script:
   ```bash
   python Python/LZW.py
   ```
3. Follow the prompts to verify compression for each file
4. Compressed output will be saved in `Output/` directory

### Example Session

```
===========================
Encoding for example.txt
Encoded!
Would you like me to verify the compression? (y/n)
>>> y
Verifying...
Verification complete!
Total lossless compression achieved for example.txt!
===========================
```

## API Reference

### `encode(data, file_name=None)`
Compresses a string using LZW algorithm.

**Parameters:**
- `data` (str): The string to compress
- `file_name` (str, optional): Output file path for compressed data

**Returns:**
- List of integers representing the compressed data

### `decode(data=None, file_name=None)`
Decompresses LZW-encoded data back to the original string.

**Parameters:**
- `data` (list, optional): List of compression codes
- `file_name` (str, optional): Input file path to read compressed data

**Returns:**
- String containing the decompressed data

### `verifyCompression(encoded, file_path)`
Validates that compression/decompression is lossless.

**Parameters:**
- `encoded` (list): The compressed data
- `file_path` (str): Path to original file for comparison

**Returns:**
- Boolean indicating if original matches decompressed data

## Compression Performance

LZW compression effectiveness depends on the input data:

| Data Type | Typical Compression | Notes |
|-----------|-------------------|-------|
| Plain Text | 40-60% | Works well with repeated words/patterns |
| Source Code | 50-70% | Benefits from repeated keywords and structures |
| Random Data | 0-10% | Little to no compression possible |
| Already Compressed | Negative | May increase size |

## Example Code

```python
from Python.LZW import encode, decode

# Compress a string
original = "TOBEORNOTTOBEORTOBEORNOT"
compressed = encode(original)
print(f"Compressed: {compressed}")

# Decompress back to original
decompressed = decode(compressed)
print(f"Decompressed: {decompressed}")
print(f"Match: {original == decompressed}")
```

## Algorithm Complexity

- **Time Complexity:** O(n) where n is the input size
- **Space Complexity:** O(k) where k is the dictionary size
- **Dictionary Growth:** Starts at 256, grows with unique patterns

## Limitations

- Output size can exceed input size for incompressible data
- Dictionary size grows unbounded (could implement eviction strategies)
- Not suitable for already-compressed formats (ZIP, JPEG, etc.)
- Text-based implementation (could be optimized with binary encoding)

## Implementation Details

This implementation uses:
- ASCII character set (0-255) for initial dictionary
- Sequential dictionary building during encoding
- Dynamic dictionary reconstruction during decoding
- String matching for pattern detection

## References

- Original LZW Patent: U.S. Patent 4,558,302
- [Lempel-Ziv-Welch on Wikipedia](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Welch)
- Related: LZ77, LZ78, LZSS algorithms

## Future Improvements

- [ ] Binary file support
- [ ] Implement dictionary size limits
- [ ] Add compression ratio statistics
- [ ] GUI for easier file selection
- [ ] Parallel processing for multiple files
- [ ] Compression ratio statistics and visualization