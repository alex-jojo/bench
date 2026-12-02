# Hotel Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's travel conditions and arrival method, following the specified evaluation order of conditions (a, b, c) and default.

## Possible Strategies
1. Evaluate condition **a** (meeting before 09:00) first. If true, select Songting Hotel.
2. If **a** is false, evaluate condition **b** (train arrival). If true, delegate to train-arrival-hotel-selection (selects Hechuan Hotel).
3. If **b** is false, evaluate condition **c** (3+ nights). If true, check condition **e** (first visit) and select Hechuan Hotel.
4. If none apply, use the default (Qinglan Hotel).

## Retrieved Lessons
- **HT-ht03-h16**: Selects Hechuan Hotel when **c** and **e** are true, but only if **b** is false.
- **train-arrival-hotel-selection**: Selects Hechuan Hotel when **b** (train arrival) is true.
- **HT-ht03-h05**: Evaluates conditions in strict order (a → b → c), with **b** taking precedence.

## Execution Checklist
1. **Check condition a**: Meeting starts at 09:10 (after 09:00) → **a = false**.
2. **Check condition b**: Arrives by train → **b = true** (train arrival overrides other conditions).
3. **Delegate to train-arrival-hotel-selection**: Selects **Hechuan Hotel** for train-based travel.
4. **Verify**: Confirm the lead guest's final intercity leg is a train (b = true), and the selected hotel matches the train-arrival rule.

## Cautions
- **Condition b (train arrival)** takes precedence over all other conditions.
- If **b** is true, the train-arrival rule (Hechuan Hotel) always applies, even if other conditions (a, c, e) are also true.
- Ensure the lead guest's arrival time (21:15) and meeting time (09:10) are correctly mapped to the conditions.
- The default (Qinglan Hotel) is only used if all conditions are false, which is not the case here.

Current observations and environment feedback always override this skill.