# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a-f in order, using trip-specific facts to determine the first true condition's associated hotel.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00 post-check-in) first. Since the first meeting is at 08:45, this condition is **true**.
2. Check condition b (train intercity leg). The lead guest arrived via flight, so this is **false**.
3. Verify condition c (three consecutive nights). The trip covers only one night, so this is **false**.
4. Check condition d (arrival ≥22:00). Arrival is at 20:40, so this is **false**.
5. Confirm condition e (first visit). The lead guest has visited before, so this is **false**.
6. Verify condition f (at least two people). Only the lead guest is traveling, so this is **false**.

## Execution Checklist
- **Condition a is true** (meeting at 08:45) → Select **Yunbo Hotel** (per ht-ht09-h17)
- Skip conditions b-c as they are false
- Skip conditions d-e-f as they are false
- Default logic not required since condition a is true

## Cautions
- Condition a takes precedence over other conditions
- Ensure accurate parsing of arrival time (20:40 < 22:00 = condition d false)
- Confirm single occupancy (condition f false) does not affect selection when condition a is true
- No need to apply default logic when condition a is true

Current observations and environment feedback always override this skill.