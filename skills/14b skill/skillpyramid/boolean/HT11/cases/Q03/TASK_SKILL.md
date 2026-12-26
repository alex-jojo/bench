# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on six trip attributes (a-f) evaluated in a predefined order.

## Possible Strategies
Evaluate conditions in the order: a (early meeting) → d (late arrival) → f (group size). Select the first true condition's mapped hotel. If all are false, use the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Evaluates conditions using trip attributes and maps them to hotels via lower-level skills.
- **HT-ht11-h09**: Maps condition a (early meeting) to Yunbo Hotel, d (late arrival) to Hechuan Hotel, and b (train arrival) to Qinglan Hotel.
- **HT-ht11-h05**: When a is true and e is false, Hechuan Hotel is not the correct choice.

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?  
   - In this case: Meeting starts at 08:20 → **True**. Select hotel mapped to condition a (Yunbo Hotel).

2. **If a is false**, check condition d: Did the lead guest arrive at or after 22:00 on the check-in date?  
   - In this case: Arrival at 23:10 → **True** (but a is already true, so this step is skipped).

3. **If a and d are false**, check condition f: Are at least two people on the trip?  
   - In this case: Lead guest + 1 colleague → **True** (but a is already true, so this step is skipped).

4. **If all are false**, use the default hotel (Songting Hotel).

## Cautions
- Assumes condition evaluation order is a → d → f (not explicitly confirmed in task description).
- Hotel mappings (a→Yunbo, d→Hechuan, b→Qinglan) are inferred from retrieved skills and may vary in other instances.
- If conflicting evidence arises (e.g., a is true but Yunbo is ruled out), prioritize environment feedback over inferred mappings.

Current observations and environment feedback always override this skill.