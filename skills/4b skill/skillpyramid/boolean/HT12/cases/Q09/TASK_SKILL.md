# Hotel Selector Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, c, d, e, f in order. If none are true, use the default (Qinglan Hotel).

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. If any condition is true, select the corresponding hotel.
3. If all conditions are false, use the default (Qinglan Hotel).

## Retrieved Lessons
- **HechuanHotelSelector**: Condition d overrides a when both are true, and Hechuan is selected if d is true.
- **HotelSelectionWithConditionPriority**: Conditions are evaluated in strict order, with d overriding a when applicable.
- **HotelSelectionWithConditionHierarchy**: First true condition determines the hotel, with overrides for d and a.
- **HT-ht12-h01**: If a is true (meeting before 09:00), Songting is selected. Otherwise, evaluate subsequent conditions.

## Execution Checklist
- Check if **a** (meeting before 09:00) is true. If yes, select Songting Hotel.
- Else, check if **b** (train arrival) is true. If yes, select Songting Hotel.
- Else, check if **c** (three nights) is true. If yes, select Qinglan Hotel.
- Else, check if **d** (arrival after 22:00) is true. If yes, select Hechuan Hotel.
- Else, check if **e** (first visit) is true. If yes, select Hechuan Hotel.
- Else, check if **f** (multiple travelers) is true. If yes, select Hechuan Hotel.
- If all conditions are false, select Qinglan Hotel (default).

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- If **d** is true and overrides **a**, select Hechuan Hotel.
- If **f** is true (multiple travelers), select Hechuan Hotel.
- The default (Qinglan Hotel) is only used if all conditions are false.
- Always prioritize the first true condition in the evaluation sequence.