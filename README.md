#### Description
Write a function to convert normal numbers to Roman Numerals.

The Romans wrote numbers using letters - I, V, X, L, C, D, M. (notice these letters have lots of straight lines and are hence easy to carve into stone tablets).

 1  => I
10  => X
 7  => VII
There is no need to be able to convert numbers larger than about 3000. (The Romans themselves didn't tend to go any higher)

To see this in practice, consider the number 1990.

In Roman numerals 1990 is MCMXC:

1000=M 900=CM 90=XC

2008 is written as MMVIII:

2000=MM 8=VIII

See also: http://www.novaroma.org/via_romana/numbers.html

It will return a string with the roman numeral.

Example 00
```
Input: 14
Output: 
Return Value: "XIV"
```

Example 01
```
Input: 79
Output: 
Return Value: "LXXIX"
```
#### Technical Definition:
In technical terms, my_roman_numerals_converter function implements can be described as a greedy algorithm.

#### Greedy Algorithm:
- Greedy Algorithm – at each step, the function chooses the largest Roman numeral value that fits into the remaining number.

- This “local optimal choice” (taking the largest value first) ensures a globally correct Roman numeral representation.
  
##### Input:

A positive integer num (typically 1–3999 for Roman numerals).

##### Output:

A string representing the Roman numeral equivalent of num.

##### Data Structures:

List of tuples (val_map): Each tuple contains (integer_value, roman_symbol), ordered from largest to smallest.

String (roman): Dynamically constructed to store the output.

##### Core Operation:

For each (value, symbol) in the ordered list:

Compute how many times value fits into num → count = num // value.

Append symbol count times to the result string.

Subtract value * count from num.

Repeat until all tuples are processed.

##### Complexity:

Time complexity: O(1) — the list of Roman numeral symbols is fixed in size, so the loop always runs a constant number of iterations.

Space complexity: O(1) for the mapping + O(n) for the output string of length proportional to the Roman numeral.

##### Correctness:

The greedy choice works here because Roman numerals are additive with specific subtractive exceptions, and the mapping list explicitly handles those cases (like IV, IX, etc.).