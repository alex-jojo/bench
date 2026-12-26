# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, considering factors like meeting times, transportation method, arrival time, first visit status, and group size.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train travel), c (three nights stay), and d (arrival after 22:00). Apply the first true condition.
2. **Default Rule**: If all three conditions (a, b, c) are false, use the default hotel selection based on remaining factors (e.g., arrival time, first visit, group size).
3. **Prioritize Train Travel**: If the lead guest arrives by train (condition b is true), select Yunbo Hotel as per retrieved skills.
4. **Check Arrival Time**: If arrival is after 22:00 (condition d is true), this may influence the default selection.

## Retrieved Lessons
- **Train Travel (b is true)**: Yunbo Hotel is the correct choice (HT-ht06-h04, HT-ht06-h11).
- **Meeting Before 09:00 (a is true)**: Yunbo Hotel is selected (HT-ht06-h05).
- **Meeting Before 09:00 (a is true)**: Qinglan Hotel is selected (HT-ht06-h02).
- **Default Rule**: When all conditions are false, the default is applied based on unmentioned factors (e.g., arrival time, first visit status).

## Execution Checklist
1. **Check Meeting Time**: Is the meeting strictly before 09:00 on the day after check-in? If true, select Yunbo Hotel.
2. **Check Transportation Method**: Is the intercity leg by train? If true, select Yunbo Hotel.
3. **Check Stay Duration**: Does the booking cover at least three consecutive nights? If true, apply the corresponding rule.
4. **Check Arrival Time**: Is the arrival after 22:00? If true, this may influence the default selection.
5. **Check First Visit**: Is this the lead guest's first visit? If true, this may influence the default.
6. **Check Group Size**: Are at least two people on the trip? If true, this may influence the default.
7. **Default Rule**: If all conditions are false, select the hotel based on remaining factors (e.g., arrival time, first visit, group size).

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d).
- Confirm that the lead guest's transportation method (car vs. train) is correctly identified.
- Verify that the arrival time is accurately noted (after 22:00 or before).
- The default selection may depend on factors not explicitly covered by the three conditions.
- Always prioritize the first true condition in the evaluation sequence.