# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in order and applying the first true condition's mapping.

## Possible Strategies
1. Evaluate conditions in the order: a → b → c → d → e → f.
2. Use the first true condition to select the corresponding hotel.
3. If all conditions are false, apply the default hotel selection logic.

## Retrieved Lessons
- **ht-ht09-h01**: If condition `b` (train arrival) is true and is the first true condition, select **Qinglan Hotel**.
- **HT-ht09-h05**: If conditions `d` (arrival ≥ 22:00) and `f` (group size ≥ 2) are true, select **Songting Hotel**.
- **condition-to-hotel-selector**: Conditions must be evaluated in strict order (a → b → c), with the first true condition determining the selection.

## Execution Checklist
1. **Check condition `a`**: Is the meeting before 09:00 on the day after check-in?  
   - **Answer**: No (meeting at 14:00).  
2. **Check condition `b`**: Is the lead guest's final intercity leg a train?  
   - **Answer**: Yes (high-speed train).  
3. **Check condition `c`**: Does the booking cover at least three consecutive nights?  
   - **Answer**: No (only one night).  
4. **Check condition `d`**: Is the arrival time ≥ 22:00 on the check-in date?  
   - **Answer**: Yes (00:20 next day).  
5. **Check condition `e`**: Is this the lead guest's first visit?  
   - **Answer**: No (visited before).  
6. **Check condition `f`**: Are there at least two people on the trip?  
   - **Answer**: Yes (3 travelers).  

**Decision**: Condition `b` is the first true condition. Select **Qinglan Hotel** based on `ht-ht09-h01`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).  
- Train arrival (`b`) overrides arrival time (`d`) if both are true.  
- Group size (`f`) only applies if earlier conditions (a, b, c) are false.  
Current observations and environment feedback always override this skill.