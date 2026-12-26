# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip by evaluating conditions a-f in strict order, with each condition mapping to a specific hotel option.

## Possible Strategies
Evaluate conditions in the sequence a → b → c → d → e → f, using the shared evaluation framework. The first true condition determines the hotel selection, with Qinglan Hotel as the default if all conditions are false.

## Retrieved Lessons
- HT-ht12-h10: When condition a is true, Hechuan Hotel is excluded, and the selection is among Songting, Yunbo, or Qinglan.
- HT-ht12-h14: Condition c (3-night stay) and d (late arrival) are evaluated after a and b.
- ht-evaluate-conditions-in-order: Conditions must be evaluated strictly in sequence a → b → c → d → e → f.

## Execution Checklist
1. Parse the trip details to identify the six facts (a-f):
   - a: Meeting starts strictly before 09:00 on the morning after check-in (true: 08:59)
   - b: Final intercity leg is a train (false: intercity coach)
   - c: Booking covers 3+ consecutive nights (true: 3 nights)
   - d: Arrival at or after 22:00 on check-in date (true: 22:00)
   - e: First visit to the destination (true)
   - f: At least two travelers (true: 2 people)

2. Evaluate conditions in order:
   - **Condition a** (true): Meeting before 09:00. If true, select Songting Hotel (per HT-ht12-h10 and HT-ht12-h12).
   - If a is false, proceed to **Condition b** (false: intercity coach). Skip to next condition.
   - **Condition c** (true): 3-night stay. If true, select the hotel mapped to c (e.g., Yunbo Hotel).
   - If c is false, proceed to **Condition d** (true: late arrival). Select the hotel mapped to d (e.g., Hechuan Hotel).
   - If d is false, proceed to **Condition e** (true: first visit). Select the hotel mapped to e (e.g., Qinglan Hotel).
   - If e is false, proceed to **Condition f** (true: 2+ travelers). Select the hotel mapped to f (e.g., Qinglan Hotel).

3. If all conditions are false, use **Qinglan Hotel** as the default.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- Verify that each of the six facts is used exactly once across conditions.
- Confirm that the mapping from conditions to hotels aligns with the company's policy (e.g., a → Songting, c → Yunbo, d → Hechuan, e/f → Qinglan).

Current observations and environment feedback always override this skill.