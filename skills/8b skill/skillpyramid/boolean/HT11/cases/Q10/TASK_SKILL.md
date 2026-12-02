# Hotel Selection with Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct hotel based on the lead guest's train arrival (condition `b = true`) and company travel policy, prioritizing condition evaluation order.

## Possible Strategies
1. Check if the first meeting is before 09:00 (condition `a`) - **False** (meeting at 14:00)
2. Verify train arrival (condition `b = true`) - **True** (high-speed train intercity leg)
3. Confirm three-night stay (condition `c`) - **False** (trip covers one night)
4. Evaluate arrival timing (condition `d`) - **True** (arrival at 00:20 on day after check-in)
5. Check first visit status (condition `e`) - **False** (lead guest has visited before)
6. Confirm group size (condition `f`) - **False** (only one traveler)

## Retrieved Lessons
- **train-arrival-hotel-selection**: Prioritize Hechuan Hotel for train intercity legs (condition `b = true`)
- **ht-ht11-h06**: Train arrival triggers Hechuan Hotel selection if `b = true` is the first true condition
- **hotel-selection-with-condition-a-exclusion**: Excludes "Yunbo Hotel" when condition `a` is true, but not applicable here

## Execution Checklist
- Confirm condition `a` is false (meeting at 14:00)
- Validate condition `b = true` (train intercity leg)
- Ensure no higher-priority condition (a-f) overrides the selection
- Return **Hechuan Hotel** as the required accommodation

## Cautions
- Assumes strict condition order (a → b → c → d → e → f) is enforced
- Requires clear separation of arrival time calculations
- Does not override condition-evaluation-logic's prioritization
- "Yunbo Hotel" exclusion only applies when condition `a` is true

Current observations and environment feedback always override this skill.