# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions in order of priority: meeting timing (a), train arrival (b), consecutive nights (c). Use the first true condition to determine the hotel. If all are false, use the default.

## Possible Strategies
1. **Check Condition a**: If the first meeting starts strictly before 09:00 (e.g., 08:59), prioritize this condition. Historical feedback (HT-ht03-h15) rules out Yunbo Hotel in such cases.
2. **Check Condition b**: If the lead guest arrives via a conventional train (or high-speed train), select **Yunbo Hotel** (per train-arrival-hotel-selector). Historical feedback (HT-ht03-h14) confirms Qinglan Hotel is invalid here.
3. **Check Condition c**: If the booking covers at least three consecutive nights, evaluate this after condition b. However, condition b takes precedence if true.
4. **Default**: If all conditions are false, select **Songting Hotel** (default per framework).

## Retrieved Lessons
- **Train Arrival Priority**: When condition b (train arrival) is true, **Yunbo Hotel** is selected, overriding other conditions (HT-ht03-h14, train-arrival-hotel-selector).
- **Meeting Timing Override**: If condition a (meeting before 09:00) is true, **Yunbo Hotel** is invalid (HT-ht03-h15). However, in this case, the meeting starts at 09:00, so condition a is false.
- **Consecutive Nights**: Condition c (≥3 nights) is true but not evaluated if condition b is true.

## Execution Checklist
- **Check Condition a**: Verify meeting time (09:00) → **False** (not strictly before 09:00).
- **Check Condition b**: Confirm train arrival (conventional passenger train) → **True**. Select **Yunbo Hotel** immediately.
- **Check Condition c**: Booking spans 3 nights → **True**, but irrelevant if condition b is true.
- **Default**: Only use **Songting Hotel** if all conditions are false.

## Cautions
- **Condition Order**: Always evaluate a → b → c. Incorrect feedback only rules out the submitted label, not the correct one.
- **Train Arrival Exclusions**: When b is true, **Qinglan Hotel** is invalid (HT-ht03-h14), but **Yunbo Hotel** is valid (train-arrival-hotel-selector).
- **Meeting Timing Conflicts**: If a were true (e.g., 08:30), **Yunbo Hotel** would be invalid (HT-ht03-h15), but this case does not apply.

Current observations and environment feedback always override this skill.