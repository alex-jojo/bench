# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a (meeting time), b (arrival method), and c (stay duration) in sequence. If all conditions are false, use the default option.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a).
2. Verify if the lead guest arrived by train (condition b).
3. Confirm if the booking covers three consecutive nights (condition c).
4. If none of the above conditions are met, use the default hotel selection.

## Retrieved Lessons
- **Condition b (train arrival)** maps to **Hechuan Hotel** when true (train-arrival-hotel-selection, ht-ht11-h06).
- **Condition a (meeting before 09:00)** excludes **Yunbo Hotel** if true (hotel-selection-with-condition-a-exclusion).
- **Condition evaluation priority**: a > b > c > d > e > f (condition-evaluation-logic).

## Execution Checklist
1. **Check condition a**:  
   - Meeting starts at 08:30 (before 09:00) → **Condition a is true**.  
   - Exclude **Yunbo Hotel** due to condition a being true (hotel-selection-with-condition-a-exclusion).  
   - **Next step**: Evaluate condition b.

2. **Check condition b**:  
   - Lead guest arrived by high-speed train → **Condition b is true**.  
   - **Select Hechuan Hotel** (train-arrival-hotel-selection, ht-ht11-h06).  

3. **Check condition c**:  
   - Stay is for 3 consecutive nights → **Condition c is true**.  
   - However, condition b already took precedence (priority order a > b > c).

4. **Default selection**:  
   - If all conditions are false, use the default (Qinglan Hotel).  

## Cautions
- **Condition a** excludes **Yunbo Hotel** but does not override the priority order.  
- **Condition b** takes precedence over condition a if both are true.  
- Ensure the arrival method (train) and meeting time are correctly interpreted.  
- If condition a is true and the mapped hotel is excluded, proceed to the next condition in priority order.  

Current observations and environment feedback always override this skill.