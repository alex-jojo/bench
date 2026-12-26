# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip metadata against ordered conditions (a, d, f) to determine the correct hotel, prioritizing the first true condition and defaulting if all are false.

## Possible Strategies
1. Parse trip metadata for arrival time, meeting time, travel method, visit status, nights, and group size.
2. Evaluate conditions a (meeting time), d (arrival time), and f (group size) in strict priority order.
3. Map the first true condition to the corresponding hotel option using historical patterns.
4. If all conditions are false, apply the default hotel selection.

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order (a → d → f). Each condition maps to a unique hotel, with the fourth option as the default.
- **HT-ht06-h08**: When a is true (meeting starts before 09:00), Songting Hotel was incorrectly selected, indicating a need to verify condition-to-hotel mappings.
- **HT-ht06-h03**: When a and e are both true, Songting Hotel is selected, but this case has e = false, requiring different logic.
- **HT-ht06-h16**: When a is true, Qinglan Hotel was incorrectly selected, suggesting a need to avoid Qinglan in such cases.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?
   - In this case: Yes (08:20 is true).
2. **If a is true**, select the hotel mapped to a, prioritizing historical patterns that avoid Songting (as per HT-ht06-h08) and Qinglan (as per HT-ht06-h16).
3. **If a is false**, check condition d: Is arrival at or after 22:00 on check-in date?
   - In this case: Yes (23:10 is true).
4. **If d is true**, select the hotel mapped to d.
5. **If d is false**, check condition f: At least two travelers including lead guest?
   - In this case: Yes (2 people).
6. **If f is true**, select the hotel mapped to f.
7. **If all are false**, apply the default hotel (not explicitly defined in this case).

## Cautions
- Condition-to-hotel mappings are not explicitly defined in the task description, relying on historical patterns.
- Avoid assuming direct mappings (e.g., a → Songting) based on partial examples (HT-ht06-h08, HT-ht06-h16).
- Default hotel selection is ambiguous without explicit rules.
- Prioritize environment feedback over static assumptions when discrepancies arise.

Current observations and environment feedback always override this skill.