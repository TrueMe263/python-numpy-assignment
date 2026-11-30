# NumPy Array Operations

A Python program that reads a list of integers into a NumPy array and performs basic statistical, slicing, and vectorized operations.

## Features
- Reads `n` integers (`2 ≤ n ≤ 100`) from standard input into a NumPy array
- Computes and displays the **maximum**, **minimum**, and **mean** (formatted to 2 decimal places)
- Extracts elements at odd indices (`1, 3, 5, ...`) using array slicing (`arr[1::2]`)
- Adds `5` to every element using vectorized addition (`arr + 5`)

## Requirements
- Python 3
- NumPy (`pip install numpy`)

## Usage
```bash
python main.py
```

### Input Format
1. First line: integer `n` (`2 ≤ n ≤ 100`)
2. Second line: `n` space-separated integers

## Sample Input & Output

### Sample 1 (Positive integers)
**Input:**
```text
5
10 20 30 40 50
```
**Output:**
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

### Sample 2 (Negative integers)
**Input:**
```text
4
-1 -2 -3 -4
```
**Output:**
```text
Maximum: -1
Minimum: -4
Mean: -2.50
Elements at indices 1, 3, 5, ...: [-2 -4]
Array after adding 5: [4 3 2 1]
```

### Sample 3 (Includes zero and non-integer mean)
**Input:**
```text
6
0 1 2 3 4 1
```
**Output:**
```text
Maximum: 4
Minimum: 0
Mean: 1.83
Elements at indices 1, 3, 5, ...: [1 3 1]
Array after adding 5: [5 6 7 8 9 6]
```
