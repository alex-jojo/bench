# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions in order: a (early morning meeting), b (train arrival), and c (consecutive nights). If all are false, use the default.

## Possible Strategies
1. **Check Condition a**: If the first meeting is before 09:00, prioritize this condition.
2. **Check Condition b**: If the lead guest arrives via train, prioritize this condition.
3. **Check Condition c**: If the booking covers at least three consecutive nights, use this condition.
4. **Default**: If all conditions are false, select the default hotel (Songting Hotel).

## Retrieved Lessons
- **Condition a (Early Meeting)**: If true, Songting Hotel is selected (HT-ht03-h09).
- **Condition b (Train Arrival)**: If true, Yunbo Hotel is prioritized (train-arrival-hotel-selector).
- **Condition c (Consecutive Nights)**: If true, evaluate against other conditions (HT-ht03-h05).
- **Default**: Songting Hotel if all conditions are false (HT-ht03-h05).

## Execution Checklist
1. **Check Meeting Time (Condition a)**: Confirm the first meeting is at 08:45 (before 09:00) → **True**.
2. **Check Arrival Method (Condition b)**: Confirm arrival via flight (not train) → **False**.
3. **Check Night Count (Condition c)**: Confirm 4 consecutive nights → **True**.
4. **Evaluate Conditions in Order**: 
   - **Condition a is true** → Select **Songting Hotel** (per HT-ht03-h09).
   - **Condition b is false** → Skip.
   - **Condition c is true** → Not evaluated due to condition a being true first.
5. **Default**: Not applicable since condition a is true.

## Cautions
- **Condition a takes priority** over other conditions (e.g., c or d) if true.
- **Flight arrivals (b = false)** require evaluation of other conditions (a, c, d, e, f).
- **Condition d (arrival after 22:00)** and **e (first visit)** are not part of the three ordered conditions but may influence the default selection.
- **Only evaluate three conditions (a, b, c)** as specified; ignore other facts unless they override the default.

Current observations and environment feedback always override this skill.