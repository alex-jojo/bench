# Hotel Selection Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip itineraries to select the appropriate contract hotel based on the company's travel policy using a structured condition evaluation framework.

## Possible Strategies
Evaluate conditions in the specified order (a → b → c → d → e → f) using the shared evaluation framework. Apply condition-specific hotel mappings and default logic when all conditions are false.

## Retrieved Lessons
- HT-ht12-h14: Use c (3-night stay), d (late arrival), and e (first visit) for scenarios involving late check-in and first-time visitors.
- HT-ht12-h10: Exclude Hechuan Hotel when condition a (early meeting) is true.
- HT-ht12-h18: Map a (early meeting), c (3-night stay), or d (late arrival) to Qinglan Hotel as the fallback when these conditions are the first true in the sequence.

## Execution Checklist
1. Parse the itinerary for:
   - Arrival time (d = true if ≥22:00 on check-in date)
   - Meeting time (a = true if <09:00 on morning after check-in)
   - Booking duration (c = true if ≥3 nights)
   - First-time visitor status (e = true if first visit)
   - Number of travelers (f = true if ≥2 people)
   - Final intercity transport type (b = true if train)

2. Evaluate conditions in order:
   - **Condition a**: Check if meeting starts strictly before 09:00 on the morning after check-in. In this case, the meeting starts at 09:30 → **a = false**.
   - **Condition b**: Check if the lead guest's final intercity leg is a train. The itinerary specifies a flight and taxi → **b = false**.
   - **Condition c**: Check if the booking covers at least three consecutive nights. The stay is for one night → **c = false**.
   - **Condition d**: Check if arrival is at or after 22:00 on check-in date. Arrival is at 19:30 → **d = false**.
   - **Condition e**: Check if this is the lead guest's first visit. Yes → **e = true**.
   - **Condition f**: Check if at least two people are traveling. Only the lead guest is traveling → **f = false**.

3. Apply condition logic:
   - Since **a, b, c, d, f = false** and **e = true**, none of the three conditions (which must use a subset of the six facts) are true. The default hotel is selected.
   - Based on retrieved skills (e.g., HT-ht12-h18), **Qinglan Hotel** is the fallback when no conditions are true.

4. Final selection:
   - **Qinglan Hotel** is selected as the default when all conditions are false.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The default hotel (Qinglan) is used only when all three conditions are false.
- Arrival time comparisons must use local time (19:30 is before 22:00).
- First-time visitor status (e) may influence condition evaluation in scenarios where e is part of a condition.
- Ensure that Hechuan Hotel is excluded when condition a is true (not the case here).

Current observations and environment feedback always override this skill.