# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a, b, c in order, or the default (d), ensuring compliance with company travel policy.

## Possible Strategies
1. **Check condition a**: A meeting starts strictly before 09:00 on the day after check-in.  
   - **True**: Prioritize this condition. Avoid "Songting Hotel" (ruled out for a).  
   - **False**: Proceed to condition b.  

2. **Check condition b**: The lead guest's final intercity leg is a train.  
   - **True**: Select "Qinglan Hotel" (confirmed in HT-ht06-h10/h15).  
   - **False**: Proceed to condition c.  

3. **Check condition c**: The booking covers at least three consecutive nights.  
   - **True**: Select the hotel mapped to this condition.  
   - **False**: Proceed to the default (d).  

4. **Default (d)**: Arrival after 22:00 on the check-in date.  
   - **True**: Select the hotel mapped to this scenario.  

## Retrieved Lessons
- **Condition a**: When true, "Songting Hotel" is invalid. The correct hotel is among Yunbo, Hechuan, or Qinglan.  
- **Condition b**: If true (train arrival), "Qinglan Hotel" is the correct choice.  
- **Default (d)**: Arrival after 22:00 (e.g., 23:10) triggers the default, but only if a, b, c are false.  

## Execution Checklist
1. **Evaluate condition a**:  
   - Meeting at 08:20 → **True**.  
   - Exclude "Songting Hotel."  

2. **Condition b**:  
   - Arrived by car → **False**.  

3. **Condition c**:  
   - 2 consecutive nights → **False**.  

4. **Default (d)**:  
   - Arrival at 23:10 (after 22:00) → **True**, but a is already true, so default is not used.  

## Cautions
- **Ambiguity in mapping**: Condition a is not explicitly linked to a hotel, but "Songting Hotel" is ruled out.  
- **Priority of conditions**: a > b > c > d. Ensure no lower-priority conditions override a.  
- **Group size (f)**: Not directly tied to conditions but may influence default decisions.  

Current observations and environment feedback always override this skill.