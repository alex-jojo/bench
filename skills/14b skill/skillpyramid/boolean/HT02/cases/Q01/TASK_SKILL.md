# Hotel Selection for Business Trip

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on the company's travel policy conditions, using a structured evaluation of arrival time, meeting schedules, and trip duration.

## Possible Strategies
Evaluate conditions in strict order (a → b → c → d → e → f), using the first true condition to determine the hotel. If no conditions apply, use the default option.

## Retrieved Lessons
- "HT-ht02-h14" (Selects Hechuan Hotel when condition b is true)
- "ht-ht02-h03" (Selects hotel based on three consecutive nights and pre-22:00 arrival)
- "HT-ht02-h19" (Selects Qinglan Hotel when condition d and c are true)

## Execution Checklist
1. **Check condition a**: Is the first meeting on the day after check-in before 09:00?  
   - In this case: Yes (08:30), so condition a is true.

2. **If condition a is true**, select the hotel mapped to condition a.  
   - However, no explicit mapping for condition a is provided in retrieved skills. This may indicate an error in condition evaluation or missing data.

3. **If condition a is false**, check condition b: Is the final intercity leg a train?  
   - In this case: Yes (high-speed train), so condition b is true.

4. **If condition b is true**, select **Hechuan Hotel** (as per HT-ht02-h14).  
   - This is the first true condition in the sequence (b), so Hechuan Hotel is selected.

5. **If condition b is false**, check condition c: Are there at least three consecutive nights?  
   - In this case: Yes (3 nights), so condition c is true.

6. **If condition c is true**, evaluate condition d: Is arrival at or after 22:00 on check-in date?  
   - In this case: No (19:30), so condition d is false.  
   - If d is false, refer to "ht-ht02-h03" for mapping (not explicitly defined in this scenario).

7. **If all conditions a, b, c are false**, use the default hotel selection.

## Cautions
- Condition evaluation order is critical. If a is true, it overrides lower-priority conditions.
- Ensure that condition mappings (e.g., b → Hechuan Hotel) are explicitly defined in retrieved skills.
- If no explicit mapping exists for a true condition, verify if the default hotel should be used or if additional data is required.

Current observations and environment feedback always override this skill.