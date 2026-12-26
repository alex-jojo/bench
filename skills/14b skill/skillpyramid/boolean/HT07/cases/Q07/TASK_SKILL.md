# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip based on the company's travel policy, considering arrival time, travel method, meeting schedules, and visit status.

## Possible Strategies
Evaluate conditions in order: 
1. Train arrival after 22:00 with early meeting (a, b, d) 
2. Three+ consecutive nights with late arrival (c, d) 
3. First visit with train arrival (e, b)
Default to Qinglan Hotel if none apply.

## Retrieved Lessons
- HT-ht07-h19: Train arrival + late arrival + early meeting → Hechuan Hotel
- HT-ht07-h11: Three+ nights + late arrival + solo travel → Qinglan Hotel
- HT-ht07-h10: Three+ nights + late arrival → Hechuan Hotel

## Execution Checklist
1. Verify arrival time is local to destination (23:10 on check-in date)
2. Check if arrival by train (intercity train) - condition b = true
3. Confirm arrival after 22:00 (d = true) 
4. Check if meeting starts before 09:00 (a = false) 
5. Verify three+ consecutive nights (c = true)
6. Confirm first visit to city (e = true)
7. Check if traveling alone (f = false)
8. Apply condition order:
   - If a, b, d all true → Hechuan Hotel
   - Else if c and d true → Hechuan Hotel
   - Else if e and b true → Hechuan Hotel
   - Else default to Qinglan Hotel

## Cautions
- Strictly follow condition evaluation order (a → c → e → default)
- Confirm all times are in local destination time
- Verify meeting time is on the morning after check-in
- Ensure "three+ consecutive nights" is evaluated before other conditions

Current observations and environment feedback always override this skill.