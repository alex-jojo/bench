# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on company policy conditions and itinerary facts.

## Possible Strategies
Evaluate three ordered conditions (a, d, b) in sequence, prioritizing arrival time, meeting schedule, and intercity travel method. Use the first matching condition to select the hotel; if none match, apply the default.

## Retrieved Lessons
- HT-ht08-h16: Qinglan Hotel is selected when arrival is by train after 22:00 and meeting is before 09:00
- HT-ht08-h10: Hechuan Hotel is selected for three-night stays with late arrival (after 22:00)
- HT-ht08-h13: Hechuan Hotel is selected when final leg is a train (condition b)
- evaluate-condition-a-check: Meeting time evaluation for condition a must be done first

## Execution Checklist
1. Parse itinerary details for:
   - Arrival time (local to destination)
   - Meeting start time (local to destination)
   - Travel method (intercity leg)
   - First-time visit status
   - Number of travelers
   - Number of consecutive nights booked

2. Evaluate condition a: Is there a meeting starting strictly before 09:00 on the morning after check-in?
   - Use evaluate-condition-a-check skill
   - If true, select hotel mapped to condition a

3. If a is false, evaluate condition d: Is arrival at or after 22:00 on check-in date?
   - If true, exclude Qinglan Hotel (per HT-ht08-h18)
   - Check if any other conditions apply (e.g., three-night stay)

4. If d is false, evaluate condition b: Is final intercity leg a train?
   - If true, select Hechuan Hotel (HT-ht08-h13)
   - If false, proceed to default

5. If all conditions a, d, b are false, select default hotel (Hechuan Hotel)

## Cautions
- Strictly follow 09:00 and 22:00 time cutoffs
- Distinguish between intercity (train) and local transportation
- Ensure all six policy facts are used exactly once across conditions
- Do not assume default hotel unless all conditions explicitly fail

Current observations and environment feedback always override this skill.