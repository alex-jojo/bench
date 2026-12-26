# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on company travel policy conditions involving arrival time, meeting schedules, and trip duration.

## Possible Strategies
Evaluate conditions a (early meeting), b (train arrival), and c (three consecutive nights) in order. If none apply, use the default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h19: Train arrival + late arrival + early meeting → Hechuan Hotel
- HT-ht07-h11: Late arrival + 3+ nights + solo travel → Qinglan Hotel
- HT-ht07-h10: 3+ nights + late arrival → Hechuan Hotel

## Execution Checklist
1. Check if condition a is true (meeting starts before 09:00 the morning after check-in). 
   - If true, select Songting Hotel.
2. If a is false, check if condition b is true (lead guest arrives by train).
   - If true, select Yunbo Hotel.
3. If b is false, check if condition c is true (booking covers at least three consecutive nights).
   - If true, select Hechuan Hotel.
4. If none of a, b, or c are true, select Qinglan Hotel as the default.

## Cautions
- Default Qinglan Hotel applies when no conditions match
- Car arrival (b=false) overrides train-based conditions
- Solo travel (f=false) affects condition evaluation
- The lead guest's first visit (e=true) is not directly used in this case but may influence other conditions

Current observations and environment feedback always override this skill.