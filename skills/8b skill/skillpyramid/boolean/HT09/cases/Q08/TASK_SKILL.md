# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on sequential evaluation of conditions a, b, c, and a default logic, mapping to one of four hotels.

## Possible Strategies
1. Parse trip details into condition parameters (a, b, c, e, f).
2. Evaluate conditions in order: a → b → c.
3. Map the first true condition to the corresponding hotel selection.
4. If all conditions are false, use the default logic.

## Retrieved Lessons
- When `b = true` (train arrival) is the first true condition, select **Qinglan Hotel** (from `ht-ht09-h01`).
- When `d = true` (arrival ≥ 22:00) and `f = true` (group ≥ 2), select **Songting Hotel** (from `HT-ht09-h05`).
- When `a = true` (meeting before 09:00), select **Yunbo Hotel** (from `ht-ht09-h07`).

## Execution Checklist
- **Check condition a**: Meeting starts before 09:00?  
  - Trip meeting is at 14:00 → **a = false**.
- **Check condition b**: Lead guest arrives via train?  
  - Final intercity leg is a high-speed train → **b = true**.
- **Check condition c**: Booking covers ≥3 nights?  
  - Trip covers one night → **c = false**.
- **Map first true condition**: Since `b = true` is the first true condition, select **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Ensure accurate parsing of arrival time and group size.
- If `b = true` but other conditions override, re-evaluate priority.
Current observations and environment feedback always override this skill.