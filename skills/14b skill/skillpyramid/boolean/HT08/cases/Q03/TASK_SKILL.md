# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) to select the correct contract hotel from four options under company policy.

## Possible Strategies
1. Check if condition a (early meeting) is true first
2. If false, check if condition c (3 nights) AND d (late arrival) are true
3. If false, check if condition e (first visit) is true
4. If false, check if condition b (train arrival) AND f (group size) are true
5. Default to Qinglan Hotel if all conditions fail

## Retrieved Lessons
- HT-ht08-h15: Meeting time before 09:00 triggers Songting Hotel
- HT-ht08-h01: Train arrival + late check-in triggers Yunbo Hotel
- atomic-condition-check: Shared operation for evaluating individual conditions

## Execution Checklist
1. Verify condition a: 
   - Meeting starts strictly before 09:00 on morning after check-in
   - In this case: 08:59 is true
2. If a is true, select Songting Hotel
3. If a is false:
   a. Verify condition c: Booking covers 3 consecutive nights (true)
   b. Verify condition d: Arrival at or after 22:00 on check-in date (false, 21:59)
   c. If c AND d are true, select Yunbo Hotel
4. If c AND d are false:
   a. Verify condition e: First visit to city (false)
   b. If e is true, select Hechuan Hotel
5. If e is false:
   a. Verify condition b: Final intercity leg is train (false, coach)
   b. Verify condition f: At least 2 people (true)
   c. If b AND f are true, select Hechuan Hotel
6. If all conditions false, select Qinglan Hotel

## Cautions
- Strictly follow condition evaluation order (a > c/d > e > b/f)
- Arrival time cutoff is 22:00 on check-in date (not next day)
- First visit status (e) is false when lead guest has visited before
- Intercity coach (not train) makes condition b false

Current observations and environment feedback always override this skill.