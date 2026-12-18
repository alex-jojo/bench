# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on trip conditions and company policy, evaluating conditions a (meeting time), b (intercity transport type), and c (booking duration) in priority order.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 (condition a). If true, select **Qinglan Hotel**.
2. If condition a is false, verify if the lead guest arrived via train (condition b). If true, select **Yunbo Hotel**.
3. If conditions a and b are false, confirm if the booking covers three consecutive nights (condition c). If true, select **Hechuan Hotel**.
4. If all conditions a, b, c are false, use the default option **Qinglan Hotel**.

## Retrieved Lessons
- **condition-order-hotel-mapping**: Conditions are evaluated in strict order (a → b → c → default). The first true condition determines the hotel selection.
- **Priority Rules**: 
  - **Qinglan Hotel** is selected if the meeting starts before 09:00 (condition a) or as the default.
  - **Yunbo Hotel** is selected if the lead guest arrives via train (condition b).
  - **Hechuan Hotel** is selected if the booking covers three consecutive nights (condition c).

## Execution Checklist
- **Check condition a**: Is the meeting starting time strictly before 09:00?  
  - Yes → Select **Qinglan Hotel**.  
  - No → Proceed to check condition b.  
- **Check condition b**: Is the lead guest's intercity leg a train?  
  - Yes → Select **Yunbo Hotel**.  
  - No → Proceed to check condition c.  
- **Check condition c**: Is the booking for three consecutive nights?  
  - Yes → Select **Hechuan Hotel**.  
  - No → Use the default **Qinglan Hotel**.

## Cautions
- **Strict Condition Order**: Always evaluate conditions in the order a → b → c → default. Do not skip or reorder.
- **Arrival Time Precision**: For condition d (arrival after 22:00), the provided arrival time (21:59) is before the cutoff, so it is irrelevant here.
- **Transport Type**: The lead guest arrived by an intercity coach (not train), so condition b is false.
- **Meeting Time**: The first meeting starts at 08:59, satisfying condition a, which takes priority over other conditions.

Current observations and environment feedback always override this skill.