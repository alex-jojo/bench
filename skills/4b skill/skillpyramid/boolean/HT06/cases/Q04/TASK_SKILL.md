# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering conditions related to arrival time, transportation mode, meeting times, and group size.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (transportation mode), c (staying nights), and default. The first true condition determines the hotel. If none are true, use the default.

## Retrieved Lessons
- HT-ht06-h04: The lead guest traveling alone (f is false) and arriving by train (b is true) may influence the selection.
- HT-ht06-h13: The final intercity leg by train (b is true) triggers condition b, which may determine the hotel.
- HT-ht06-h08: When a meeting starts before 09:00 (a is true), the hotel is determined by condition a, but the correct hotel may differ based on other factors.

## Execution Checklist
1. **Check Condition a**: Meeting starts strictly before 09:00 on the morning after check-in. If true, use the hotel associated with condition a.
2. **Check Condition b**: Final intercity leg is a train (b is true). If true, use the hotel associated with condition b.
3. **Check Condition c**: Booking covers at least three consecutive nights. If true, use the hotel associated with condition c.
4. **Default**: If none of the above conditions are true, use the default hotel.

## Cautions
- Ensure the correct conditions are evaluated in order (a, b, c).
- Verify that the arrival time and transportation mode align with the conditions.
- The default hotel should be used only if all three conditions are false.