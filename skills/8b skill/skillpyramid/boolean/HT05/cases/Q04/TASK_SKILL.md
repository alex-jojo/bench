# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy conditions and the trip itinerary.

## Possible Strategies
1. Evaluate conditions in order: **a** (meeting before 09:00), **b** (train arrival), **c** (three consecutive nights).
2. Use the first true condition to determine the hotel.
3. If all conditions are false, use the default option.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: 
  - Conflicting evidence exists (Qinglan Hotel in HT-ht05-h02 and HT-ht05-h20, Hechuan Hotel in HT-ht05-h11). 
  - Prioritize **Qinglan Hotel** as the most consistent choice for **a** based on direct alignment with the meeting time (08:59).
- **Condition b (train arrival)**: 
  - False in this case (intercity coach, not train).
- **Condition c (three consecutive nights)**: 
  - True, but **a** takes precedence in evaluation order.
- **Default**: 
  - Only applicable if all conditions are false, which is not the case here.

## Execution Checklist
1. **Check condition a**: 
   - Meeting starts at 08:59 (strictly before 09:00) → **True**.
2. **Check condition b**: 
   - Lead guest arrived by intercity coach (not train) → **False**.
3. **Check condition c**: 
   - Booking covers 3 consecutive nights → **True** (but **a** is already true).
4. **Select hotel**: 
   - First true condition is **a** → Choose **Qinglan Hotel** (most consistent with retrieved skills).

## Cautions
- Conflicting signals for **a** in retrieved skills; prioritize **Qinglan Hotel** based on direct alignment with the meeting time.
- Ensure the evaluation order (a > b > c) is strictly followed.
- Verify arrival time (21:59) does not affect **d** (arrival before 22:00 is **false**, but **a** already overrides).

Current observations and environment feedback always override this skill.