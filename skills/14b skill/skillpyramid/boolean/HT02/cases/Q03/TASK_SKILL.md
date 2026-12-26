# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip itinerary by evaluating conditions a→b→c→d→e→f in strict order, selecting the first true condition to determine the hotel.

## Possible Strategies
1. Parse trip details to extract facts: arrival time, meeting time, trip duration, visit status, transport type.
2. Evaluate conditions in sequence using core condition evaluation logic.
3. Map the first true condition to the corresponding hotel option.

## Retrieved Lessons
- **HT-ht02-h19**: When conditions c (≥3 consecutive nights) and d (arrival ≥22:00) are true, Qinglan Hotel is selected.
- **ht-ht02-h17**: If condition d is the first true in the sequence, Yunbo Hotel is selected.
- **core-condition-evaluation-logic**: Conditions must be evaluated in strict order (a→b→c→d→e→f).

## Execution Checklist
1. **Check condition a**: Is the meeting before 09:00 on the morning after check-in?  
   - False (meeting starts at 09:10).
2. **Check condition b**: Is the final intercity leg a train?  
   - True (intercity train arrival).
3. **Check condition c**: Is the stay ≥3 consecutive nights?  
   - True (5 consecutive nights).
4. **Check condition d**: Is arrival ≥22:00 on check-in date?  
   - True (arrival at 23:10).
5. **Map the first true condition**:
   - Since condition **b** is true first, select the hotel mapped to condition **b** (not explicitly defined in retrieved skills, but default logic applies if all three conditions are false).
   - However, conditions **c** and **d** are also true, which map to Qinglan Hotel (HT-ht02-h19).

## Cautions
- Ensure conditions are evaluated in strict order (a→b→c→d→e→f).
- Avoid assuming hotel mappings not explicitly defined in retrieved skills.
- Handle edge cases for default selection if all conditions are false.

Current observations and environment feedback always override this skill.