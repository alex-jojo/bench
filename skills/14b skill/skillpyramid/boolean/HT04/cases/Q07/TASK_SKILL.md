# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel from four options based on pre-defined conditions derived from trip itinerary details.

## Possible Strategies
Evaluate conditions in strict priority order (a → b → c), using the first true condition to select the corresponding hotel. If all conditions are false, apply the default hotel.

## Retrieved Lessons
- **ht-ht04-abstract-condition-eval**: Conditions must be evaluated in the exact sequence a → b → c. The first true condition determines the hotel selection.
- **HT-ht04-h15**: When condition **a** (meeting before 09:00) is true, **Yunbo Hotel** is the correct choice, even if other conditions (like b or c) are also true.
- **HT-ht04-h17**: When **a** is true and **e** is false, **Songting Hotel** is ruled out. The correct hotel is likely **Yunbo Hotel** under these conditions.

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?  
   - In this case: **Yes** (meeting at 08:45 → a = true).
   - If true, select **Yunbo Hotel** (based on HT-ht04-h15 and HT-ht04-h05).

2. **If a is false**, check condition b: Is the lead guest's final intercity leg a train?  
   - In this case: **No** (flight → b = false).

3. **If b is false**, check condition c: Does the booking cover at least three consecutive nights?  
   - In this case: **No** (1 night → c = false).

4. **If all conditions are false**, apply the default hotel.  
   - In this case: **a is true**, so the default is not used.

## Cautions
- **Strict Evaluation Order**: Always evaluate conditions in the sequence a → b → c. Do not skip or reorder.
- **Arrival Time Precision**: Use local time for all comparisons (e.g., 00:20 the day after check-in is treated as **d = true**).
- **Interpret "Intercity Leg" Correctly**: Only trains (including high-speed or conventional) count as valid for condition b. Flights, buses, or cars do not.

Current observations and environment feedback always override this skill.