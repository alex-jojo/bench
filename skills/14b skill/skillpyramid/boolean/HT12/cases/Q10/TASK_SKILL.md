# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip by evaluating conditions a-f in priority order (a → b → c → d → e → f) and selecting the first true condition's mapped hotel or the default.

## Possible Strategies
1. Evaluate conditions in strict order: a (meeting time < 09:00), b (train arrival), c (3+ nights), d (arrival ≥22:00), e (first visit), f (group travel)
2. Use instance-specific condition-to-hotel mappings from the standardized evaluation framework
3. Apply exclusion rules for specific condition combinations (e.g., d=true and e=true excludes Qinglan Hotel)

## Retrieved Lessons
- HT-ht12-h14: When d=true (arrival ≥22:00) and e=true (first visit), Qinglan Hotel must be excluded
- standardized-condition-evaluation: Conditions must be evaluated in strict priority order (a→b→c→d→e→f)
- HT-ht12-h13: Train arrival (b=true) and late check-in (d=true) with a=false map to Yunbo Hotel

## Execution Checklist
1. Parse itinerary details for:
   - Meeting time (a)
   - Travel method (b)
   - Nights booked (c)
   - Arrival time (d)
   - First visit status (e)
   - Group size (f)
2. Evaluate conditions in priority order:
   - a: Meeting starts before 09:00? (True in this case)
   - b: Arrived by train? (True)
   - c: 3+ consecutive nights? (False)
   - d: Arrival ≥22:00 on check-in date? (True)
   - e: First visit to city? (False)
   - f: At least two people? (True)
3. Select hotel based on first true condition:
   - a is true (meeting at 08:20) → hotel mapped to condition a
   - If no condition is true, select default hotel

## Cautions
- Must ensure condition facts are mutually exclusive across conditions
- Default hotel selection requires all conditions to be false
- Arrival time must be interpreted in local destination time
- If condition a is true, evaluation stops immediately and does not consider lower-priority conditions
- Qinglan Hotel is explicitly excluded when d=true and e=true (not applicable here as e=false)

Current observations and environment feedback always override this skill.