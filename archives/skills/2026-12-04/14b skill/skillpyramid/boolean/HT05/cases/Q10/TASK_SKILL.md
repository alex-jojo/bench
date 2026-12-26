# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel Selection with Policy Constraints. Select the appropriate contract hotel based on a company's travel policy using a fixed priority of conditions.

## Possible Strategies
Evaluate conditions in the order: a (early meeting), c (three+ nights), d (late arrival), e (first visit), b (train travel), f (group size). Select the first true condition's mapped hotel. If all conditions are false, use the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Conditions must be evaluated in the exact order: a > c > d > e > b > f.
- **hotel-selection-condition-framework**: Hotel mappings are instance-specific and must not be conflated across different skills.
- **HT-ht05-h12**: When a, c, d, e are false, and b and f are true, the default (Yunbo Hotel) is used if no conditions are triggered.

## Execution Checklist
1. **Parse Trip Details**: Identify arrival time (20:40), meeting time (14:00), guest status (first visit), transportation (high-speed train), and group size (3 travelers).
2. **Map Facts to Conditions**:
   - a: False (meeting at 14:00 > 09:00).
   - c: False (1 night < 3 nights).
   - d: False (arrival at 20:40 < 22:00).
   - e: True (first visit).
   - b: True (train travel).
   - f: True (3 travelers).
3. **Evaluate Conditions in Order**:
   - a: False.
   - c: False.
   - d: False.
   - e: True (first condition in this sequence).
   - b: True (but e is already true, so e is evaluated first).
   - f: True (but e is already true).
4. **Select Hotel**:
   - If **e AND f** are true (first visit + group size ≥ 2), select **Songting Hotel**.
   - If **b** is true (train travel), select **Yunbo Hotel**.
   - Default to **Hechuan Hotel** if all conditions are false.

## Cautions
- Ensure conditions are evaluated in the exact order: a > c > d > e > b > f.
- Hotel mappings are instance-specific; do not assume relationships between untested conditions.
- The default (Hechuan Hotel) is used only when all conditions are false.
- If **e AND f** is true, prioritize that condition over **b** (train travel).

Current observations and environment feedback always override this skill.