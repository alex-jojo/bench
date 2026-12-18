# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions a, b, c, d, e, f in sequence and applying the first true condition's mapping. If all conditions are false, use the default hotel selection.

## Possible Strategies
1. Evaluate conditions in the order: a (meeting before 09:00), b (train intercity leg), c (three consecutive nights), d (arrival at or after 22:00), e (first visit), f (at least two people).
2. Use the first true condition to determine the hotel mapping.
3. If no conditions are met, default to Qinglan Hotel.

## Retrieved Lessons
- **Condition-evaluation-process**: Conditions must be evaluated in sequence (a → b → c → d → e → f), with the first true condition determining the selection.
- **ht-ht05-h07**: Selects Yunbo Hotel when both **b** (train arrival) and **d** (arrival at or after 22:00) are true. However, this does not apply here since the lead guest arrived by coach (**b** is false).
- **ht-ht05-h11**: Selects Hechuan Hotel when **a** (meeting before 09:00) is true. This does not apply here since **a** is false.
- **ht-ht05-h02**: Selects Qinglan Hotel when **a** is true. This does not apply here since **a** is false.

## Execution Checklist
1. **Check condition a**: The meeting starts at 09:00, which is not strictly before 09:00 → **a is false**.
2. **Check condition b**: The lead guest arrived by intercity coach → **b is false** (only true for train).
3. **Check condition c**: The booking covers 3 consecutive nights → **c is true**.
4. **Check condition d**: Arrival is at 22:00 → **d is true** (arrival at or after 22:00).
5. **Check condition e**: First visit → **e is true**.
6. **Check condition f**: Two travelers → **f is true**.

**First true condition**: **c** (three consecutive nights). However, no explicit hotel mapping exists for **c** in the retrieved skills.  
**Fallback**: If **c** is true and no mapping exists, default to Qinglan Hotel (as per **ht-ht05-h02** and other defaults).

## Cautions
- Ensure accurate interpretation of each condition's truth value.
- Verify that the lead guest's intercity leg and arrival time are correctly classified.
- Be aware that the default (Qinglan Hotel) may apply if all conditions are false or if no explicit mapping exists for the first true condition.
- The default hotel (Qinglan Hotel) is used when no conditions are met or when mappings for the first true condition are unclear.