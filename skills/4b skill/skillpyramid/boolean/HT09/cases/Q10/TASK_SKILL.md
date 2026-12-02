# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a-f) when evaluating business trip itineraries. Conditions prioritize meeting time (a), intercity transport type (b), booking duration (c), arrival timing (d), first visit (e), and group size (f).

## Possible Strategies
1. Check condition a (meeting time) first. If true, select Songting Hotel.
2. If a is false, check condition b (train arrival). Since arrival is by coach, b is false.
3. Check condition c (≥3 nights). True, so select Hechuan Hotel.
4. If c is false, check condition d (arrival ≥22:00). Arrival is at 21:59, so d is false.
5. Check condition e (first visit). False, as the lead guest has visited before.
6. Check condition f (group size). True, so select Qinglan Hotel.
7. If all conditions false, use default hotel (Qinglan Hotel).

## Retrieved Lessons
- HT-ht09-h11: Songting Hotel for condition a (early meeting).
- HT-ht09-h09: Hechuan Hotel for condition b (train arrival).
- HT-ht09-h17: General condition-based selection logic.
- HT-ht09-h08: Priority evaluation of conditions a-f.

## Execution Checklist
- Check if condition a (meeting before 09:00) is true. Meeting starts at 08:59 → **a is true**.
- If a is true, select **Songting Hotel**.
- If a is false, check condition b (train arrival). Arrival by coach → **b is false**.
- Check condition c (≥3 nights). Booking is for 3 nights → **c is true**. Select **Hechuan Hotel**.
- If c is false, check condition d (arrival ≥22:00). Arrival at 21:59 → **d is false**.
- Check condition e (first visit). Lead guest has visited before → **e is false**.
- Check condition f (group size). 2 travelers → **f is true**. Select **Qinglan Hotel**.
- If all conditions false, use default **Qinglan Hotel**.

## Cautions
- Conditions must be checked in strict order (a-f). Do not skip a condition.
- Verify arrival timing against 22:00 cutoff for condition d.
- Ensure group size (f) is checked only if previous conditions are false.
- Current observations and environment feedback always override this skill.