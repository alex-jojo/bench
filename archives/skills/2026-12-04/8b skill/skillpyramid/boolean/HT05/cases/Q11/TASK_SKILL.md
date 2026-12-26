# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on company travel policy conditions, prioritizing the first true condition among a, b, c, or using the default if all are false.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (three consecutive nights).
2. Map the first true condition to the corresponding hotel using retrieved lessons.
3. Use the default if all conditions are false.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: 
  - If true, select **Qinglan Hotel** (HT-ht05-h20). 
  - If true, **exclude Songting Hotel** (HT-ht05-h06). 
- **Condition b (train arrival)**: 
  - If true, select **Hechuan Hotel** (HT-ht05-h05) or **Yunbo Hotel** (HT-ht05-h16). 
- **Condition c (three consecutive nights)**: No direct mapping in retrieved skills, but this case satisfies it.

## Execution Checklist
1. **Check condition a**: Meeting starts at 09:00 → **false**.
2. **Check condition b**: Arrived by intercity coach (not train) → **false**.
3. **Check condition c**: Booking covers 3 consecutive nights → **true**.
4. **Map condition c**: No direct hotel mapping in retrieved skills. 
5. **Default selection**: If all conditions false, use default (unspecified in retrieved skills).

## Cautions
- No direct mapping for condition c (three consecutive nights) in retrieved skills.
- Default selection logic is unclear without additional data.
- Prioritize condition a or b when applicable; condition c requires further guidance.

Current observations and environment feedback always override this skill.