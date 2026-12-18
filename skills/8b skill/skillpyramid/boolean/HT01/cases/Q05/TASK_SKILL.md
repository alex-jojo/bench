# Hotel Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on priority conditions (a → b → c → default) for a business trip with specific itinerary details.

## Possible Strategies
1. Check if the first meeting is before 09:00 (condition a). If true, select Qinglan Hotel.
2. If condition a is false, check if the lead guest arrived via train (condition b). If true, select Yunbo Hotel.
3. If conditions a and b are false, check if the booking covers three consecutive nights (condition c). If true, select Hechuan Hotel.
4. If all conditions a-c are false, default to Qinglan Hotel.

## Retrieved Lessons
- Condition a (meeting before 09:00) maps to Qinglan Hotel (confirmed by H05, H10).
- Condition b (train arrival) maps to Yunbo Hotel (confirmed by H03, H16).
- Condition c (three consecutive nights) maps to Hechuan Hotel (confirmed by H15, H20).
- Default selection is Qinglan Hotel (confirmed by H12, H14).

## Execution Checklist
- **Check condition a:** First meeting at 08:45 (before 09:00) → **True**. Select Qinglan Hotel immediately.
- **Verify other conditions:** 
  - Condition b (flight arrival) → False.
  - Condition c (one night stay) → False.
  - Condition d (arrival at 20:40 < 22:00) → False.
  - Condition e (not first visit) → False.
  - Condition f (only one traveler) → False.
- **Decision:** Since condition a is true, select **Qinglan Hotel** without evaluating lower-priority conditions.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default).
- The default (Qinglan Hotel) is only used when all conditions a-c are false.
- Accurate timing data is critical for conditions a and d.

Current observations and environment feedback always override this skill.