# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate trip conditions (a, b, c, d) in order of priority and delegate to the train-arrival-late-check-in skill when conditions b and d are both true.

## Possible Strategies
1. Check if condition a (meeting starts before 09:00) is true. If true, select Yunbo Hotel.  
2. If a is false, check if conditions b (train arrival) and d (arrival after 22:00) are both true. If so, select Yunbo Hotel via the train-arrival-late-check-in skill.  
3. If b/d are false, check if condition c (three consecutive nights) is true. If true, select Hechuan Hotel.  
4. If c is false, check if condition d (arrival after 22:00) is true. If true, select Yunbo Hotel.  
5. If none apply, use the default hotel selection logic.

## Retrieved Lessons
- **HT-ht11-h09**: When condition a is true (meeting before 09:00), select Yunbo Hotel.  
- **HT-ht11-h10**: When condition c is true (three nights) and b/d are false, select Hechuan Hotel.  
- **HT-ht11-h07**: When conditions b and d are both true, select Yunbo Hotel.  
- **hotel-selection-based-on-condition-priority**: Evaluate conditions in strict priority order (a → b → c → d).

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:30 (before 09:00) → **true**.  
2. **Apply condition a rule**: Select **Yunbo Hotel**.  
3. **Verify no overriding conditions**: Conditions b (train arrival) and d (arrival after 22:00) are false (arrival at 19:30).  
4. **Confirm first true condition**: Condition a is the first true condition, so no further checks are needed.

## Cautions
- Always evaluate conditions in strict priority order (a → b → c → d).  
- If condition a is true, it overrides all other conditions.  
- Ensure arrival time (d) is checked only if condition a is false.  
- The default hotel selection is not explicitly defined in the task, but the framework assumes it aligns with the most general rule.  

Current observations and environment feedback always override this skill.