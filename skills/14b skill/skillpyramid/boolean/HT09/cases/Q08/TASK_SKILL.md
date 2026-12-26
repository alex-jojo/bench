# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on company travel policy conditions for business trips.

## Possible Strategies
Evaluate conditions a, e AND d, b, c in sequence. Use the first true condition to select from hotel options. When condition b (train arrival) is true and e (first visit) is false, select Hechuan Hotel.

## Retrieved Lessons
- HT-ht09-h20: Select Hechuan Hotel when condition d (arrival after 22:00) is the first true condition.
- evaluate-first-true-condition-for-hotel-selection: Evaluate conditions in the sequence [a, e AND d, b, c, default].
- HT-ht09-h09: Select Hechuan Hotel when condition b (train arrival) is the first true condition.

## Execution Checklist
1. Parse trip details to identify:
   - Arrival time (00:20 after check-in date) → d = true
   - Travel method (high-speed train) → b = true
   - First visit status (false)
   - Meeting time (14:00) → a = false
   - Number of travelers (1) → f = false
   - Nights booked (1) → c = false

2. Evaluate conditions in order:
   - a (false) → skip
   - e AND d (false AND true = false) → skip
   - b (true) → select Hechuan Hotel

3. Map first true condition (b) to Hechuan Hotel.

## Cautions
- Must follow strict evaluation order: a → e AND d → b → c → default
- Only use hotel rules for the first true condition
- Condition e (first visit) is false in this case, so HT-ht09-h12 (Yunbo Hotel for b+e) does not apply
- Default selection is Songting Hotel if all conditions are false

Current observations and environment feedback always override this skill.