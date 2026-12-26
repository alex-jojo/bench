# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options based on the company's travel policy, which evaluates conditions in a specific order (a > b > c > default).

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if condition a (early meeting) is true → select Songting Hotel
2. If a is false, check if condition b (train arrival) and c (3+ nights) are true → select Songting Hotel
3. If neither a nor b+c are true, check if condition c (3+ nights) and d (late arrival) and e (first visit) are true → select Hechuan Hotel
4. Default to Qinglan Hotel if none of the above apply

## Retrieved Lessons
- HT-ht12-h12: When condition a is true (meeting before 09:00), Songting Hotel is selected and Hechuan is excluded
- HT-ht12-h15: When conditions b (train arrival) and c (3+ nights) are both true, Songting Hotel is selected
- HT-ht12-h14: When conditions c (3+ nights), d (late arrival), and e (first visit) are true, Hechuan Hotel is selected

## Execution Checklist
1. Parse itinerary details:
   - Meeting time after check-in (08:59 is condition a = true)
   - Lead guest's final transportation (conventional train = condition b = true)
   - Booking duration (3 nights = condition c = true)
   - Hotel arrival time (21:59 = condition d = false)
   - First visit status (false = condition e = false)
   - Number of travelers (only lead guest = condition f = false)

2. Evaluate conditions in order:
   - Condition a: Meeting starts strictly before 09:00 (true)
   - Condition b: Train arrival and 3+ nights (true)
   - Condition c: 3+ nights, late arrival, and first visit (false)

3. Select hotel based on first true condition:
   - Since condition a is true, select Songting Hotel
   - If condition a were false, check if b and c are true (both true) → select Songting
   - If both a and b+c are false, check if c, d, and e are true (false) → default to Qinglan

## Cautions
- Ensure correct interpretation of time cutoffs (22:00 for condition d)
- Verify if "only lead guest" affects condition f (minimum 2 people)
- Confirm train type for condition b (conventional train = true)

Current observations and environment feedback always override this skill.