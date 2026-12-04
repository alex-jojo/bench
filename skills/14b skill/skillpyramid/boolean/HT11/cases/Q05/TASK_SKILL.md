# Business Travel Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on the lead guest's travel context, including arrival time, meeting schedule, intercity travel method, visit status, stay duration, and group size.

## Possible Strategies
Evaluate conditions (a-f) in order using the following mappings:
1. If condition a (meeting before 09:00) is true → Songting Hotel
2. If condition d AND e (arrival after 22:00 AND first visit) is true → Yunbo Hotel
3. If condition b AND f (train travel AND group size ≥2) is true → Hechuan Hotel
4. Default to Qinglan Hotel if all conditions are false

## Retrieved Lessons
- hotel-selection-abstract-framework: Sequential condition evaluation with default fallback
- HT-ht11-abstract-decision-tree: Structured decision framework for hotel selection
- HT-ht11-h19: Train travel (b) and group size (f) combination maps to Hechuan Hotel

## Execution Checklist
1. **Parse trip details**:
   - Check-in date and arrival time (20:40 on check-in date → d = false)
   - Meeting schedule (14:00 on day after check-in → a = false)
   - Intercity travel method (high-speed train → b = true)
   - Stay duration (1 night → c = false)
   - Visit status (first visit → e = true)
   - Group size (3 travelers → f = true)

2. **Evaluate conditions in order**:
   - Condition 1: a = false (meeting at 14:00)
   - Condition 2: d AND e = false AND true = false (arrival at 20:40)
   - Condition 3: b AND f = true AND true = true (train + 3 travelers)

3. **Select first true condition**:
   - Condition 3 (b AND f) is true → Hechuan Hotel

4. **Fallback to default**:
   - Only used if all conditions are false (not applicable here)

## Cautions
- Ensure each of the six facts is used exactly once across conditions
- Default Qinglan Hotel is only used when all conditions are false
- Time comparisons must use local destination time as specified

Current observations and environment feedback always override this skill.