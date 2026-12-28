# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, evaluating conditions related to arrival time, transportation mode, and trip duration.

## Possible Strategies
Evaluate conditions in order (a, b, c) and select the first true condition's hotel. If none are true, use the default. Conditions involve arrival time, transportation type, and trip duration.

## Retrieved Lessons
- **select-hechuan-on-train-arrival**: Train arrival (condition b) → Hechuan Hotel.
- **YunboHotelSelector**: Meeting before 09:00 (condition a) → Yunbo Hotel.
- **HT-ht09-h01**: Train arrival (condition b) → Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - Meeting is at 14:00 → **False**.

2. **Check condition b**: Lead guest's final intercity leg is a train.  
   - High-speed train → **True**.  
   - **Select Hechuan Hotel** (per `select-hechuan-on-train-arrival`).

3. **Check condition c**: Booking covers at least three consecutive nights.  
   - Trip is one night → **False**.  
   - Not applicable since condition b is already true.

## Cautions
- Ensure conditions are evaluated in strict order.  
- Prioritize train arrival (condition b) over other factors.  
- Verify all facts are applied correctly.  
- Current observations and environment feedback always override this skill.