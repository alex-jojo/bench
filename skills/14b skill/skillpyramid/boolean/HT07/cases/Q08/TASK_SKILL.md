# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on company travel policy rules involving meeting times, arrival methods, stay duration, and other trip facts.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if a (early meeting) is true → select Songting Hotel
2. If not, check if c (three-night stay) is true → select Qinglan Hotel
3. If not, check if d (late arrival) is true → select Hechuan Hotel
4. If all three are false, use default Qinglan Hotel

## Retrieved Lessons
- HT-ht07-h13: Songting Hotel is selected when a (early meeting) is true
- HT-ht07-h16: Qinglan Hotel is selected when c (three-night stay) is true
- HT-ht07-h06: Songting Hotel is selected when e (first visit) and f (≥2 travelers) are true
- HT-ht07-h10: Qinglan Hotel is fallback when a, b, c are all false

## Execution Checklist
1. Parse trip facts:
   - Meeting starts at 08:59 (a = true)
   - Three consecutive nights (c = true)
   - Arrival at 21:59 (d = false)
   - First visit? No (e = false)
   - Arrived by coach (b = false)
   - 2 travelers (f = true)

2. Evaluate conditions in order:
   - a is true → select Songting Hotel
   - If a were false, check c (true) → select Qinglan Hotel
   - If both a and c were false, check d (false) → proceed to default

3. Final selection:
   - Songting Hotel is correct because a is true

## Cautions
- Conditions must be evaluated in strict order (a → c → d)
- Arrival time cutoffs (22:00) and meeting time cutoffs (09:00) are critical
- Default selection (Qinglan Hotel) is only used when a, c, and d are all false
- Do not override conditions with unrelated facts

Current observations and environment feedback always override this skill.