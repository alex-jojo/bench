# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) to select the appropriate contract hotel from four options, using the first true condition or a default rule.

## Possible Strategies
1. Parse trip facts (arrival time, meeting schedule, travel method, group size, etc.)
2. Map facts to conditions a-f using explicit definitions
3. Evaluate conditions in strict order (a → f)
4. Select hotel associated with the first true condition
5. Use default hotel if all conditions are false

## Retrieved Lessons
- **hotel-selection-protocol**: Conditions must be evaluated in sequence (a → f) with the first true condition determining the hotel selection.
- **HT-abstract-hotel-selection**: Default hotel is used only when all conditions are explicitly false.
- **HT-ht01-h07**: Early morning meetings (a) and first-time visits (e) may influence hotel selection, but require explicit condition-to-hotel mapping.

## Execution Checklist
1. **Parse Trip Facts**
   - Check arrival time: 20:40 on check-in date → d = false
   - Check meeting time: 14:00 the next day → a = false
   - Check travel method: Flight (not train) → b = false
   - Check stay duration: 1 night → c = false
   - Check first visit: Yes → e = true
   - Check group size: 3 travelers → f = true

2. **Map Facts to Conditions**
   - Condition 1: a (meeting before 09:00) = false
   - Condition 2: b (train arrival) = false, e (first visit) = true, f (group size) = true
   - Condition 3: d (arrival after 22:00) = false, c (3+ nights) = false

3. **Evaluate Conditions in Sequence**
   - Condition 1: a = false → Skip
   - Condition 2: (e AND f) = true → Select associated hotel
   - Condition 3: (d OR c) = false → Skip

4. **Select Hotel**
   - Based on retrieved skill HT-ht01-h05, when e and f are true, Qinglan Hotel is selected.

5. **Verify**
   - Ensure no higher-priority condition was overlooked
   - Confirm that e and f are the only true facts
   - Validate that Qinglan Hotel is the correct mapping for (e AND f)

## Cautions
- Must ensure correct mapping of facts to conditions, as each fact is used exactly once across the three conditions.
- Default hotel selection must be clearly defined when all conditions are false.
- Hotel-to-condition mappings may require additional data if not explicitly defined in the task context.

Current observations and environment feedback always override this skill.