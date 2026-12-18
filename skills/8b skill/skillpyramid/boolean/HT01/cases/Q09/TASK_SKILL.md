# Hotel Selection by Condition Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions, prioritizing early meetings, train arrivals, and consecutive nights.

## Possible Strategies
Evaluate conditions in order: a (meeting before 09:00) → b (train arrival) → c (three consecutive nights). Use the first true condition's mapped hotel. If all false, use the default (Qinglan Hotel).

## Retrieved Lessons
- **condition-order-hotel-mapping**: 
  - Condition **a** (meeting before 09:00) → **Qinglan Hotel**
  - Condition **b** (train arrival) → **Yunbo Hotel**
  - Condition **c** (three consecutive nights) → **Hechuan Hotel**
  - Default → **Qinglan Hotel**

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00?  
   - Yes → Select **Qinglan Hotel**  
   - No → Proceed to condition b  
2. **Check condition b**: Did the lead guest arrive via train?  
   - Yes → Select **Yunbo Hotel**  
   - No → Proceed to condition c  
3. **Check condition c**: Is the booking for three consecutive nights?  
   - Yes → Select **Hechuan Hotel**  
   - No → Use default (**Qinglan Hotel**)  

## Cautions
- Prioritize conditions in strict order: **a → b → c → default**.  
- Ensure accurate interpretation of "consecutive nights" (trip duration must be ≥3 nights for condition c).  
- The default (**Qinglan Hotel**) is only used when all conditions a, b, c are false.  

Current observations and environment feedback always override this skill.