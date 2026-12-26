

## Condition Evaluation Rules
1. Check condition a (meeting time) first
2. If a is true, select hotel for a
3. Else check condition b (transport type)
4. If b is true, select hotel for b
5. Else check condition c (night count)
6. If all false, use default hotel

## Condition-Option Mapping
- a true → Qinglan Hotel
- b true → Yunbo Hotel
- c true → Hechuan Hotel
- Default → Songting Hotel

## Condition Evaluation
Evaluate conditions in the specified order (a → b → c). Select the first true condition's corresponding option. If all conditions are false, use the default option.

## Condition Evaluation Rules
1. Check conditions in strict order: a → b → c. Select the first true condition's corresponding hotel.
2. For condition d: arrival ≥22:00 on check-in date OR ≥00:20 next day for same booked night.

## Fallback Rule
When all conditions (a, b, c) are false, select the default option as specified in the task structure.
