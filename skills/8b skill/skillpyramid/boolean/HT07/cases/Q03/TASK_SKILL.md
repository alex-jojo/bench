# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions related to the trip itinerary.

## Possible Strategies
1. Evaluate conditions a, b, c in order. If any are true, use the first true condition.
2. If all conditions a-c are false, apply the default condition (d).
3. Map the result to the appropriate hotel based on the conditions or default.

## Retrieved Lessons
- **Condition a** (meeting before 09:00) is false (meeting at 09:10).
- **Condition b** (train arrival) is false (arrival by car).
- **Condition c** (three consecutive nights) is false (2 nights).
- **Condition d** (arrival after 22:00) is true (arrival at 23:10).
- **Condition e** (first visit) is false (has visited before).
- **Condition f** (multiple people) is false (traveling alone).

Since conditions a, b, and c are false, the default condition (d) applies. The default (d) corresponds to the hotel that accommodates late arrivals. Based on the feedback that Qinglan Hotel was incorrect for condition a (which is false here), and no other conditions override, the correct hotel is **Qinglan Hotel**.

## Execution Checklist
- Confirm the meeting time is after 09:00 (a = false).
- Confirm the arrival is by car (b = false).
- Confirm the stay is 2 nights (c = false).
- Confirm arrival after 22:00 (d = true).
- Use the default condition (d) to select the hotel.

## Cautions
- Ambiguity in condition mapping requires reliance on default logic when conditions a, b, c are false.
- Ensure accurate interpretation of arrival times and intercity transport modes.
- The correct hotel for condition d is not explicitly stated in the retrieved skills, but Qinglan Hotel is the only option not ruled out by other conditions.