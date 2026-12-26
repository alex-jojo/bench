# Hotel Selection for Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel for trips arriving via train using shared condition evaluation logic with train-specific exclusions.

## Possible Strategies
Evaluate conditions in order a → b → c. If condition a (meeting before 09:00) is true, prioritize it. If condition b (train arrival) is true and evaluates first, select Qinglan Hotel. If condition c (three consecutive nights) is true and evaluates first, select Hechuan Hotel. If all conditions are false, use the default.

## Retrieved Lessons
- HT-ht06-h17: Selects Qinglan Hotel when train arrival (condition b) is true and evaluated first.
- HT-ht06-h14: Selects Hechuan Hotel when three consecutive nights (condition c) is true and evaluated first.
- hotel-selection-train-arrival: Excludes Yunbo Hotel for train arrivals and uses shared condition evaluation logic.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 (08:20 is true).  
2. **Check condition b**: Train arrival (true).  
3. **Check condition c**: 5 consecutive nights (true).  
4. **Evaluate order**: Condition a is true first, but no direct hotel mapping exists.  
5. **Default**: If all conditions false, use default (not applicable here).  
6. **Final selection**: Based on condition b (train arrival) being true and evaluated first, select **Qinglan Hotel**.

## Cautions
- Condition a takes precedence over condition b even if both are true.  
- Ensure the lead guest's first visit status (condition e) is correctly evaluated.  
- Default selection should only be used if all three conditions (a, b, c) are false.  
Current observations and environment feedback always override this skill.