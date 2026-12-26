# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the company's travel policy by evaluating conditions in priority order (a → b → c) and mapping the first true condition to its corresponding hotel option.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (intercity leg), c (stay duration)
2. Map the first true condition to the corresponding hotel:
   - Condition a: Songting Hotel (HT-ht03-h15)
   - Condition b: Yunbo Hotel (condition-b-yunbo-hotel)
   - Condition c: Default hotel selection
3. If all conditions are false, use the default option

## Retrieved Lessons
- HT-ht03-h15: Condition a (meeting before 09:00) maps to Songting Hotel
- condition-b-yunbo-hotel: Train arrival (condition b) selects Yunbo Hotel
- HT-ht03-h10: Condition e (first visit) and b (train) trigger Songting Hotel
- condition-a-hechuan-hotel: Condition a maps to Hechuan Hotel (conflicting mapping)
- HT-ht03-h11: Condition d (arrival after 22:00) selects Yunbo Hotel

## Execution Checklist
1. Confirm the scheduled check-in date and time
2. Verify the meeting schedule (a condition)
3. Check the lead guest's intercity travel method (b condition)
4. Confirm the stay duration (c condition)
5. Evaluate conditions in order: a → b → c
6. Map the first true condition to the corresponding hotel:
   - If condition a is true: Select **Songting Hotel** (HT-ht03-h15)
   - If condition b is true: Select **Yunbo Hotel** (condition-b-yunbo-hotel)
   - If condition c is true: Use default selection
   - If all conditions are false: Use default option
7. Validate that the selected hotel aligns with the first true condition and company policy

## Cautions
- Conflicting mappings for condition a (Songting Hotel vs Hechuan Hotel)
- Ensure condition evaluation order (a → b → c) is strictly followed
- Verify the correct mapping for condition a based on the company's policy
- Be aware that condition e (first visit) and b (train) may trigger Songting Hotel but only if a is false
- The default option should be used only when all conditions are false
Current observations and environment feedback always override this skill.