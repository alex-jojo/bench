# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip details against six structured conditions (a-f) to select the correct contract hotel from four options, following a strict evaluation order with a fallback default.

## Possible Strategies
1. Parse trip details to determine truth values for conditions a-f
2. Evaluate three ordered conditions (determined by task structure) in sequence
3. Select the first true condition's mapped hotel or default if all conditions are false

## Retrieved Lessons
- hotel-selection-condition-evaluation: Sequential evaluation of conditions with fallback to default
- HT-ht02-h05: Meeting before 09:00 (condition a) maps to Qinglan Hotel
- HT-ht02-h11: Train + 3 nights (conditions b & c) may map to a different hotel but is secondary to earlier conditions

## Execution Checklist
1. Determine condition truth values:
   - a: Meeting starts strictly before 09:00 on day after check-in (true: 08:30)
   - b: Final intercity leg is train (true: high-speed train)
   - c: 3+ consecutive nights (true: 3 nights)
   - d: Arrival ≥22:00 on check-in date (false: 19:30)
   - e: First visit to destination (true)
   - f: ≥2 travelers (true)

2. Evaluate conditions in order:
   - Condition 1: a (true) → select Qinglan Hotel (as per HT-ht02-h05)
   - If a were false, evaluate b AND c (true) → select hotel mapped to this condition
   - If both were false, evaluate e AND f (true) → select hotel mapped to this condition
   - If all three conditions are false, use default hotel

## Cautions
- Must strictly follow ordered condition evaluation sequence
- Arrival time cutoff (22:00) is critical for condition d
- Train travel (condition b) is distinct from other intercity transport
- Condition mappings to hotels are not explicitly defined in task rules

Current observations and environment feedback always override this skill.