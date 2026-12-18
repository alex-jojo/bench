# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), and c (consecutive nights) in order. Use the first true condition to select the hotel. If all are false, use the default option.

## Possible Strategies
1. Evaluate conditions in strict priority order: a → b → c → default
2. For condition a (meeting before 09:00): Select Qinglan Hotel
3. For condition b (train arrival): Select Hechuan Hotel
4. For condition c (three consecutive nights): Select Hechuan Hotel
5. For default (all conditions false): Use fallback hotel selection

## Retrieved Lessons
- When condition a is true (meeting at 08:30), select Qinglan Hotel
- When condition b is true (train arrival), select Hechuan Hotel
- When condition c is true (3 consecutive nights), select Hechuan Hotel
- First-time visits (e) and single travelers (f) influence default selection

## Execution Checklist
1. Check if meeting starts strictly before 09:00 (08:30 → true)
2. Verify train arrival (high-speed train → b = true)
3. Confirm 3 consecutive nights (c = true)
4. Evaluate conditions in order a → b → c → default
5. Select hotel based on first true condition (a takes priority)

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default)
- Ensure arrival time (19:30) does not trigger condition d (arrival after 22:00)
- Single traveler (f = false) affects default selection logic
- First-time visit (e = true) may influence default decisions

Current observations and environment feedback always override this skill.