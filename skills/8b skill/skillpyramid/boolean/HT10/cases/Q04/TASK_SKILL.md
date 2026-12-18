# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (early meeting), b (intercity transport type), c (night count), d (arrival time cutoff), e (first visit), and f (group size) in sequence. Apply the first true condition's mapping or default policy.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → d → e → f.
2. Use the first true condition to determine the hotel selection.
3. Apply instance-specific adjustments for conflicting conditions (e.g., prioritize a over d).

## Retrieved Lessons
- **Condition a priority**: When a is true (meeting before 09:00), prioritize its mapping unless explicitly overridden.
- **Car arrival (b=false)**: Excludes train-specific mappings (e.g., Yunbo Hotel).
- **Qinglan Hotel exclusion**: Avoid Qinglan Hotel when a is true and b is false.
- **Arrival time (d=true)**: Only applies if a, b, and c are false.

## Execution Checklist
1. **Verify condition a**: Meeting at 08:20 → **a = true**.
2. **Check condition b**: Arrived by car → **b = false**.
3. **Confirm condition c**: 2 consecutive nights → **c = false**.
4. **Evaluate condition d**: Arrival at 23:10 → **d = true**.
5. **Confirm condition e**: Lead guest has visited before → **e = false**.
6. **Verify condition f**: 2 people on trip → **f = true**.
7. **Apply priority rules**: Since **a = true** is the first true condition, select **Hechuan Hotel** (per condition-a-hotel-selector and HT-ht10-h16).

## Cautions
- **Condition a overrides**: Even if d = true, a = true takes priority.
- **Qinglan Hotel exclusion**: Avoid selecting Qinglan Hotel when a = true and b = false.
- **Group size (f=true)**: May influence availability but not the selection logic.
- **First visit (e=false)**: Does not affect selection in this case.

Current observations and environment feedback always override this skill.