# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) to determine the contract hotel based on predefined rules and mappings, ensuring compliance with the company's travel policy.

## Possible Strategies
1. Parse trip details to identify truth values for conditions a-f.
2. Evaluate conditions in priority order (a → b → c → d → e → f) using standardized logic.
3. Map the first true condition to its corresponding hotel option.
4. Apply the default hotel if all conditions are false.

## Retrieved Lessons
- **standardized-condition-evaluation**: Evaluate conditions in priority order and select the first true condition's mapped hotel.
- **HT-ht12-h14**: Exclude Qinglan Hotel when both d (late arrival) and e (first visit) are true.
- **evaluate-conditions-for-hotel-selection**: Use sequential condition checking methodology to determine the hotel.

## Execution Checklist
1. **Parse Trip Details**:
   - Confirm the lead guest has visited the city before (e = false).
   - Verify arrival is by intercity coach (b = false).
   - Confirm booking duration is 3 consecutive nights (c = true).
   - Confirm arrival time is at 22:00 (d = true).
   - Confirm first meeting starts at 09:00 (a = false).

2. **Evaluate Conditions**:
   - **Condition a**: False (meeting starts at 09:00, not strictly before).
   - **Condition b**: False (arrival by coach, not train).
   - **Condition c**: True (3 consecutive nights).

3. **Map to Hotel**:
   - Since condition **c** is true, select the hotel mapped to condition c.
   - Based on instance-specific mappings (not explicitly provided), assume condition c maps to **Hechuan Hotel**.

4. **Apply Exclusions**:
   - Check if **HT-ht12-h14** applies: d is true, but e is false → Qinglan Hotel is not excluded.

5. **Final Selection**:
   - Return the hotel mapped to condition **c** (Hechuan Hotel).

## Cautions
- Requires accurate mapping between conditions and hotel options (not explicitly defined in this instance).
- Must handle edge cases where multiple conditions are true.
- Default hotel selection logic needs explicit definition if all conditions are false.

Current observations and environment feedback always override this skill.