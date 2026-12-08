# Python Tutorial

Practice programs for learning Python fundamentals, pattern printing, and introductory data structures and algorithms. Most files are standalone examples that can be run individually.

## Folder overview

- `basics/` contains beginner Python examples and one small C example.
- `dsa/` contains introductory data-structure and algorithm exercises.
- `exercises/` is reserved for additional practice problems and is currently empty.
- `pattern/` contains nested-loop pattern-printing exercises.
- `.vscode/` contains workspace-specific Visual Studio Code settings.

## Python file guide

### `basics/`

| File | What it demonstrates |
| --- | --- |
| `bi.py` | Converts a positive decimal integer to binary by collecting remainders from repeated division by 2. |
| `p1.py` | Variables and basic types, type conversion, and string/numeric operations. |
| `p2.py` | Reads two names and ages, prints a sentence, and calculates the absolute age difference. |
| `p3.py` | String length and positive/negative-index slicing. |
| `p4.py` | Assignment, comparison, logical, membership, and bitwise operators. |
| `p5.py` | List mutation, indexing and slicing, sorting, and a nested-list matrix. |
| `p6.py` | Tuple repetition/concatenation/counting and set intersection, union, and difference. |
| `p7.py` | Dictionary insertion, removal, lookup, and access to keys, values, and items. |
| `p9 while.py` | Nested `while` loops and counters to print a growing sequence of rows. |
| `p10.py` | `for` loops over ranges and collections, even-number ranges, `enumerate()`, and dictionary items. |
| `p11.py` | Builds and prints a list of doubled values, then iterates over a student-to-mark dictionary. |
| `p11a.py` | Splits a string into words, iterates over its characters, and creates a reversed iterator. |
| `p12.py` | Uses a function to repeat a number's digit five times and combines the result with another number. |
| `p13.py` | Accepts keyword arguments with `**kwargs` and prints each key/value pair. |
| `p13a.py` | Sorts a list of student dictionaries by age using a `lambda` key function. |
| `p13b.py` | Calculates a factorial recursively, with a base case for 1. |
| `P13c.py` | Defines nested functions to calculate and print the sum, difference, product, and quotient of two values. |
| `sumstring.py` | Adds the numeric digits found in a string while ignoring non-digit characters. |

### `dsa/`

| File | What it demonstrates |
| --- | --- |
| `armstrong.py` | Raises each digit to the number of digits and sums the powers, illustrating an Armstrong-number calculation. |
| `foctors.py` | Finds factor pairs by checking divisors up to the square root of a number. |
| `freq_map.py` | Counts list values with dictionaries and retrieves the frequency of a selected value. |
| `p1.py` | Counts the digits in an integer using repeated integer division. |
| `palindrome.py` | Reverses an integer digit by digit and checks whether it equals the original. |

### `pattern/`

| File | What it prints |
| --- | --- |
| `p1.py` | A 5-by-5 square of asterisks. |
| `p2.py` | Five rows, each containing the numbers 1 through 5. |
| `p3.py` | Five rows where each row repeats its row number. |
| `p4.py` | A left-aligned number triangle counting from 1 up to each row number. |
| `p5.py` | A left-aligned triangle that repeats each row number across that row. |
| `p6.py` | A growing triangle of descending numbers, from each row number down to 1. |
| `p7.py` | Rows of descending numbers starting at 5, with each successive row one number longer. |
| `p8.py` | A shrinking triangle that starts at 5 and counts down to each row's endpoint. |
| `p9.py` | A shrinking triangle that starts each row at its row number and counts down to 1. |
| `p10.py` | An attempted right-aligned growing asterisk triangle; the indentation loop currently prints `1` characters instead of spaces. |
| `p11.py` | A centered, growing asterisk pyramid. |
| `p12.py` | A centered asterisk diamond made from an increasing pyramid and a decreasing inverted pyramid. |

## Disclaimer

This repository is provided for educational and informational purposes only. The code is supplied "as is," without warranties of any kind. Review and test code before using it, especially in production or other consequential settings. You are responsible for how you use or modify these examples.
