# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) in sequence to select the appropriate contract hotel, with Qinglan Hotel as the fallback if all conditions are false.

## Possible Strategies
1. Parse trip facts (arrival time, meeting schedule, travel method, stay duration, visit status, group size)
2. Evaluate conditions in order: a → d → e (based on retrieved skill patterns)
3. Apply hotel mapping for the first true condition
4. Use Qinglan Hotel if no conditions are true

## Retrieved Lessons
- hotel-selection-abstract-framework: Sequential condition evaluation with default fallback
- HT-ht11-abstract-decision-tree: Condition evaluation order and hotel mappings
- HT-ht11-h01: e AND c → Hechuan Hotel (not applicable here)
- HT-ht11-h05: a → Qinglan Hotel (a is false here)
- HT-ht11-h09: a AND d → Yunbo Hotel (both false here)

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in
   - False (meeting at 09:30)
2. **Check condition d**: Arrival at or after 22:00 on check-in date
   - False (arrival at 19:30)
3. **Check condition e**: First visit to destination city
   - True (first visit)
4. **Select hotel**: 
   - No explicit mapping for e alone in retrieved skills
   - Default to Qinglan Hotel since no condition explicitly maps to e in this context

## Cautions
- Condition evaluation order is critical (a → d → e)
- No direct mapping for e alone in current skill set
- Default (Qinglan Hotel) applies when no condition explicitly matches
- Verify that all conditions are evaluated in sequence

Current observations and environment feedback always override this skill.