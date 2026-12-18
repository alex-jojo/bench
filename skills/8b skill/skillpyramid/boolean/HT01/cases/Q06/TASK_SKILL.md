# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on travel policy conditions a (early meeting), b (train arrival), c (consecutive nights), and a default fallback.

## Possible Strategies
Evaluate conditions in priority order: a → b → c → default. Use the first true condition's mapped hotel. If all conditions are false, use the default.

## Retrieved Lessons
- **condition-order-hotel-mapping**: Conditions are evaluated in fixed order (a → b → c → default). Each condition maps to a specific hotel:
  - **a (meeting before 09:00)** → Qinglan Hotel
  - **b (train arrival)** → Yunbo Hotel
  - **c (three consecutive nights)** → Hechuan Hotel
  - **Default** → Qinglan Hotel

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00?  
   - If **true**, select **Qinglan Hotel** and complete.  
   - If **false**, proceed to condition b.  

2. **Check condition b**: Is the lead guest's intercity leg a train (not coach/flight/car)?  
   - If **true**, select **Yunbo Hotel** and complete.  
   - If **false**, proceed to condition c.  

3. **Check condition c**: Is the booking for at least three consecutive nights?  
   - If **true**, select **Hechuan Hotel** and complete.  
   - If **false**, proceed to default.  

4. **Default**: If all conditions a, b, c are false, select **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated in **strict order**: a → b → c → default.  
- Ensure accurate interpretation of arrival time (d) and intercity leg type (b).  
- The default (Qinglan Hotel) is only used when all conditions are explicitly false.  
- Verify that "three consecutive nights" (c) aligns with the booking duration.  
Current observations and environment feedback always override this skill.