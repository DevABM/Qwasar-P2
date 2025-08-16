## Task
The task here is to write a function to convert normal numbers to Roman Numerals.
for example if we give 14 as input the function should return its roman number "XIV"

## Description

- In technical terms, my_roman_numerals_converter function implements can be described as a greedy algorithm.
- Greedy Algorithm: at each step, the function chooses the largest Roman numeral value that fits into the remaining number.
- This “local optimal choice” (taking the largest value first) ensures a globally correct Roman numeral representation.
- Input: A positive integer num (typically 1 to 3000 for Roman numerals).
- Output: A string representing the Roman numeral equivalent of num.
- Data Structures:

List of tuples (val_map): Each tuple contains (integer_value, roman_symbol), ordered from largest to smallest.

String (roman): Dynamically constructed to store the output.

- Core Operation:

For each (value, symbol) in the ordered list:

Compute how many times value fits into num → count = num // value.

Append symbol count times to the result string.

Subtract value * count from num.

Repeat until all tuples are processed.
## Installation 
here python function is used. the function is written using greedy algorithm.

## Usage

- Complexity: the list of Roman numeral symbols is fixed in size, so the loop always runs a constant number of iterations.
Space complexity: O(1) for the mapping + O(n) for the output string of length proportional to the Roman numeral.
- Correctness:
The greedy choice works here because Roman numerals are additive with specific subtractive exceptions, and the mapping list explicitly handles those cases (like IV, IX, etc.).

## The Core Team
<span><i>Made at <a href='https://qwasar.io'>Qwasar SV -- Software Engineering School</a></i></span>
<span><img src=https://storage.googleapis.com/qwasar-public/qwasar-logo_50x50.png  width='20px' /></span>