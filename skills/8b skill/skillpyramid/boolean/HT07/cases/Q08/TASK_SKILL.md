# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions and company travel policies when multiple criteria apply.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (intercity leg), c (consecutive nights)
2. Use the first true condition to determine the hotel
3. If all conditions are false, use the default option

## Retrieved Lessons
- When condition a (meeting before 09:00) is true, Qinglan Hotel is ruled out (HT-ht07-h18)
- When condition c (3 consecutive nights) is true and e (first visit) is false, Yunbo Hotel is ruled out (HT-ht07-h10)
- When condition b (train arrival) is true, Songting Hotel (HT-ht07-h06) or Hechuan Hotel (HT-ht07-h14) may apply
- Condition a takes precedence over other conditions

## Execution Checklist
1. Confirm trip details: 
   - 2 travelers (f = true)
   - Lead guest has visited before (e = false)
   - Arriving by coach (b = false)
   - 3 consecutive nights (c = true)
   - Arrival at 21:59 (d = false)
   - Meeting at 08:59 (a = true)
2. Evaluate conditions in order:
   - Condition a is true (meeting before 09:00)
   - Conditions b, c, d, e, f are false or irrelevant
3. Apply condition a: 
   - Rule out Qinglan Hotel (HT-ht07-h18)
   - Rule out Songting Hotel (HT-ht07-h04)
   - Remaining options: Yunbo Hotel or Hechuan Hotel
4. Consider condition c (3 consecutive nights):
   - HT-ht07-h10 rules out Yunbo Hotel for c = true
   - Final selection: Hechuan Hotel

## Cautions
- Condition a takes precedence over other conditions
- Default option is only used when all conditions are false
- Arrival time and meeting times must be carefully checked against policy thresholds
- Avoid selecting hotels associated with conditions that are not met

Current observations and environment feedback always override this skill.