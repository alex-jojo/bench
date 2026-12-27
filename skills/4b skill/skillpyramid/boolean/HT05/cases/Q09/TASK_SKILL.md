# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering arrival time, transportation type, stay duration, and first-time visit status.

## Possible Strategies
Evaluate conditions in order (a, b, c) and select the first true condition. If none are true, use the default. Conditions involve meeting time, transportation type, stay duration, and first-time visit status.

## Retrieved Lessons
- **HT-ht05-h13**: When the lead guest's final intercity leg is a train (b is true) and the stay is for three nights (c is true), the hotel is Qinglan Hotel. However, feedback rules out Qinglan Hotel in this scenario.
- **HT-ht05-h11**: When condition a (meeting before 09:00) is true, Hechuan Hotel is selected. However, in this case, a is false.
- **HT-ht05-h09**: When condition a is true, the hotel is not Qinglan Hotel. This aligns with feedback ruling out Qinglan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. In this case, the meeting starts at 09:00, so a is false.
2. **Check condition b**: Lead guest arrives by train (conventional passenger train). Since the arrival is by train, b is true.
3. **Check condition c**: Booking covers at least three consecutive nights. This is true (3 nights).
4. **Check condition d**: Hotel arrival is at or after 22:00. This is true (arrival at 22:00).
5. **Check condition e**: Lead guest is visiting the city for the first time. This is true.
6. **Check condition f**: At least two people are on the trip. This is true.

Since condition b is the first true condition, the hotel is determined by b. However, feedback rules out Qinglan Hotel, so the correct hotel must be Hechuan Hotel, which aligns with the first visit and train arrival.

## Cautions
- Ensure conditions are evaluated in strict order. Verify all facts (a-f) are used exactly once across conditions and default.
- Feedback overrides the default selection. If the submitted label is incorrect, the correct hotel must be determined by other conditions or the default.
- When condition b is true (train arrival), the hotel selection should consider first visit status (e) and arrival timing (d).