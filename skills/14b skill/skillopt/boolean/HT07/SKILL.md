

## Condition Evaluation Order
Always evaluate conditions in this sequence: a → b → c. Use the first true condition; if all are false, apply the default.

## Hotel Selection Logic
Each true condition maps to a specific hotel:
- If condition a is true → Songting Hotel
- If condition b is true → Yunbo Hotel
- If condition c is true → Hechuan Hotel
- Default → Qinglan Hotel

## Default Hotel Selection
If no conditions (a, b, c) are met, select **Qinglan Hotel** as the default option.

## Intercity Leg Type (b)
- **True**: Final leg is a train (high-speed or conventional)
- **False**: Final leg is flight, bus, or car
