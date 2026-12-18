# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (intercity transport), and c (stay duration) sequentially.
2. **Prioritize First True Condition**: The first true condition determines the hotel selection.
3. **Eliminate Invalid Options**: Use retrieved lessons to rule out hotels based on condition triggers (e.g., Songting Hotel is invalid when a is true).
4. **Default Fallback**: If all primary conditions are false, use the default option based on remaining factors (e.g., first visit, arrival time).

## Retrieved Lessons
- **HT-ht04-h17**: When **a** (meeting before 09:00) is true, **Songting Hotel** is invalid.
- **HT-ht04-h07**: When **a** is true, **Hechuan Hotel** is a valid option (based on historical data).
- **HT-ht04-h10**: When **e** (first visit) is true and **a** is false, **Yunbo Hotel** is invalid.
- **condition-evaluation-hotel-selection**: Conditions must be evaluated in strict order (a → b → c), with the first true condition overriding subsequent ones.

## Execution Checklist
1. **Check Condition a**: 
   - Is the first meeting strictly before 09:00? (Yes, 08:30)
   - **Action**: Rule out **Songting Hotel** (per HT-ht04-h17).
2. **Check Condition b**: 
   - Is the intercity leg a train? (Yes, high-speed train)
   - **Action**: This is true but secondary to **a**.
3. **Check Condition c**: 
   - Is the stay 3 consecutive nights? (Yes)
   - **Action**: This is true but secondary to **a**.
4. **Determine Hotel**:
   - Since **a** is true and **Songting Hotel** is invalid, select from **Hechuan Hotel**, **Yunbo Hotel**, or **Qinglan Hotel**.
   - Based on HT-ht04-h07, **Hechuan Hotel** is a valid option when **a** is true.

## Cautions
- **Condition Order Matters**: Always evaluate **a** before **b** or **c**.
- **Inconsistent Mapping**: The exact hotel for **a** is not definitively mapped in all cases (e.g., HT-ht04-h05 conflicts with HT-ht04-h07).
- **Default Use**: Only use the default if all conditions (a, b, c) are false. In this case, **a** is true, so the default is not applicable.

Current observations and environment feedback always override this skill.