# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions, prioritizing the first true condition in the evaluation order. If all conditions are false, use the default option.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), c (three consecutive nights) in sequence.
2. **Default to Songting Hotel**: If all three conditions are false, select Songting Hotel as the default.
3. **Handle Special Cases**: 
   - If condition e (first visit) or f (group size ≥2) is true, these factors influence the selection but only if earlier conditions (a, b, c) are false.

## Retrieved Lessons
- **Condition a (Meeting Timing)**: If true, Songting Hotel is selected (HT-ht03-h09). However, this scenario's meeting is at 14:00 (after 09:00), so condition a is false.
- **Condition b (Train Arrival)**: If true, Yunbo Hotel is prioritized (train-arrival-hotel-selector). However, this scenario uses a flight, making condition b false.
- **Condition c (Three Nights)**: This trip covers only one night, so condition c is false.
- **Default Rule**: When all conditions a–c are false, Songting Hotel is the default (framework).

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00?  
   - **Answer**: No (meeting at 14:00). Skip to next condition.
2. **Check Condition b**: Is the intercity leg a train?  
   - **Answer**: No (flight). Skip to next condition.
3. **Check Condition c**: Does the booking cover at least three consecutive nights?  
   - **Answer**: No (one night). Skip to default.
4. **Default Selection**: If all conditions a–c are false, select **Songting Hotel**.

## Cautions
- **Flight vs. Train**: Condition b is false for flights, requiring reliance on default or other conditions.
- **First Visit (e) and Group Size (f)**: These factors are not explicitly mapped to hotels in the framework but may influence the default selection.
- **Priority Order**: Conditions are strictly evaluated in sequence (a → b → c). Do not override this order.

Current observations and environment feedback always override this skill.