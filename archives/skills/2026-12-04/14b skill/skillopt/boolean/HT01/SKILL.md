

## Condition Evaluation Order
Always evaluate conditions in this strict sequence: a → b → c → default. Use the first true condition to select the hotel; later conditions are ignored if an earlier one is true.

## Intercity Transport Classification
Condition b is true only for trains (high-speed or conventional). Flights, buses, and cars always make condition b false.

## Fact Assignment Rules
Each of the six facts (a-f) appears exactly once across the three conditions. Ensure no fact is reused in multiple conditions during evaluation.

## Default Hotel Selection
If all conditions (a, b, c) are false, use the default hotel specified in the task structure. Never assume a hotel based on partial condition matches.
