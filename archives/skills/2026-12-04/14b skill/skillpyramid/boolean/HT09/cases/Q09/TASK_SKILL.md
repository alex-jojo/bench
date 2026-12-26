# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions in order and select the first applicable hotel from four options based on company policy.

## Possible Strategies
1. Parse trip details to identify relevant facts (a-f)
2. Evaluate three ordered conditions using the facts:
   - Condition 1: a (meeting starts before 09:00)
   - Condition 2: (b AND d) (train arrival after 22:00)
   - Condition 3: e (first visit to city)
3. Map the first true condition to its corresponding hotel:
   - a → Yunbo Hotel
   - (b AND d) → Hechuan Hotel
   - e → Yunbo Hotel
   - Default → Qinglan Hotel

## Retrieved Lessons
- HT-ht09-h07: Select Yunbo Hotel when condition a (early morning meeting) is true
- HT-ht09-h09: Select Hechuan Hotel when (b AND d) are true
- HT-ht09-h19: Select Yunbo Hotel if the lead guest's first visit (e) is true

## Execution Checklist
1. Verify the lead guest's arrival mode (b = true for train)
2. Check meeting start time (a = true if before 09:00)
3. Confirm check-in date arrival time (d = false for 21:59)
4. Evaluate condition order:
   - If a is true → select Yunbo Hotel
   - Else if (b AND d) is true → select Hechuan Hotel
   - Else if e is true → select Yunbo Hotel
   - Else → select Qinglan Hotel (default)

## Cautions
- Must follow strict condition evaluation order (a → b AND d → e)
- Arrival time cutoff (22:00) is critical for condition d
- Lead guest's first visit status (e) and group size (f) impact condition evaluation
- Default hotel (Qinglan) is only used when all conditions are false

Current observations and environment feedback always override this skill.