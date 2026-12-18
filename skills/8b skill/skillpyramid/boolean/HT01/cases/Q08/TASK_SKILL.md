# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating conditions a (early meeting), b (train arrival), and c (consecutive nights) in priority order.

## Possible Strategies
1. **Check condition a**: If the first meeting after check-in starts before 09:00, select Qinglan Hotel.
2. **Check condition b**: If the lead guest arrived via train (not coach, flight, or car), select Yunbo Hotel.
3. **Check condition c**: If the booking covers at least three consecutive nights, select Hechuan Hotel.
4. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **condition-order-hotel-mapping** (prioritizes conditions a, b, c in sequence; maps a → Qinglan, b → Yunbo, c → Hechuan, default → Qinglan).

## Execution Checklist
- **Condition a**: Verify the first meeting starts before 09:00 (e.g., 08:30 is true).  
  - **Result**: True (meeting at 08:30).  
  - **Action**: Select **Qinglan Hotel**.  
- **Condition b**: Confirm the lead guest's final intercity leg is a train (high-speed or conventional).  
  - **Result**: True (planned route is a high-speed train).  
  - **Action**: If a is false, select **Yunbo Hotel**.  
- **Condition c**: Check if the booking covers three consecutive nights.  
  - **Result**: False (stay is for one night).  
  - **Action**: Proceed to default.  
- **Default**: If all conditions are false, select **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated in strict order: **a → b → c → default**.  
- The default selection is **Qinglan Hotel** unless overridden by a higher-priority condition.  
- Ensure the lead guest's intercity transport type (train) is explicitly confirmed.  
- Arrival time (19:30) and stay duration (one night) do not affect conditions a, b, or c directly.  

Current observations and environment feedback always override this skill.