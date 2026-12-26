# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the company's travel policy conditions, prioritizing the first true condition from a, b, c, or default logic.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00), b (train intercity leg), c (three consecutive nights)
2. If any condition is true, select the corresponding hotel
3. If all conditions are false, apply default logic based on d (arrival ≥22:00), e (first visit), f (group size)

## Retrieved Lessons
- **ht-ht09-h05**: Prioritize Songting Hotel for late arrivals (d=true)
- **ht-ht09-h19**: Yunbo Hotel is preferred for first-time visitors (e=true)
- **ht-ht09-h09**: Consider lead guest travel method (flight) and trip characteristics
- **ht-ht09-h04**: Exclude Qinglan Hotel for single-occupancy first-time visitors arriving after 22:00

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00? (Current: False)
2. **Check condition b**: Train intercity leg? (Current: False - flight)
3. **Check condition c**: Three consecutive nights? (Current: True)
4. **If condition c is true**: Select hotel associated with extended stay options
5. **If all conditions false**: 
   - Check d (arrival ≥22:00): True (23:00)
   - Check e (first visit): True
   - Exclude Qinglan Hotel
   - Select from Songting, Yunbo, or Hechuan

## Cautions
- Ambiguous condition overlaps (e.g., d and e both true)
- Ensure evaluation order (a → b → c) is strictly followed
- Default logic must explicitly exclude Qinglan Hotel for single-occupancy first-time visitors
- Flight arrival (b=false) affects train-specific mappings

Current observations and environment feedback always override this skill.