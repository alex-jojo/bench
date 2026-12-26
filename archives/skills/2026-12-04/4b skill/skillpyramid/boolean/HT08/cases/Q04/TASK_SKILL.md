# Hotel Selection Based on Arrival and First Visit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on arrival timing and first-visit status when other conditions (a, b, c) are not met.

## Possible Strategies
1. Evaluate conditions a, b, c in order. If none are true, use the default logic based on arrival timing (d), first-visit status (e), and group size (f).
2. When d is true (arrival after 22:00), e is true (first visit), and f is false (single traveler), select Hechuan Hotel.
3. If the lead guest arrives by train (b is true), delegate to the validated train-arrival-to-yunbo-hotel skill.

## Retrieved Lessons
- HT-ht08-h10: Select Hechuan Hotel when d and e are true and b is false.
- HT-ht08-h18: Use Yunbo Hotel if b is true (train arrival) and d is true.
- HT-ht08-h13: Delegates to train-arrival-to-yunbo-hotel skill when b is true.

## Execution Checklist
- Check if condition a (meeting before 09:00) is true. If true, select Hechuan Hotel.
- Check if condition b (train arrival) is true. If true, delegate to train-arrival-to-yunbo-hotel skill.
- Check if condition c (booking for at least 3 nights) is true. If true, select Hechuan Hotel.
- If all three conditions (a, b, c) are false:
  - Verify d (arrival after 22:00) is true.
  - Confirm e (first visit) is true.
  - Check f (group size) is false.
  - Select Hechuan Hotel based on d, e, and f.

## Cautions
- Ensure arrival time is after 22:00 and that the lead guest is visiting the city for the first time.
- Do not override train arrival logic (b is true) unless explicitly stated in the conditions.
- If the lead guest arrives by car (b is false), prioritize d and e for hotel selection.
- Always verify the current observation and environment feedback override any predefined logic.