# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined conditions (a, c, d, e, b, f) in a fixed priority order to determine the appropriate contract hotel, with fallback to a default option if no conditions are met.

## Possible Strategies
Evaluate conditions in the strict order: a > c > d > e > b > f. The first true condition determines the hotel selection. If no conditions are true, use the default.

## Retrieved Lessons
- **hotel-selection-condition-evaluator**: Provides the condition evaluation framework, emphasizing strict order and instance-specific mappings.
- **hotel-selection-framework**: Defines the priority order (a > c > d > e > b > f) and the use of instance-specific condition-to-hotel mappings.
- **HT-ht05-h12**: Highlights that the default (Yunbo Hotel) is used when all conditions fail, but condition-to-hotel mappings are instance-specific.

## Execution Checklist
1. **Parse Trip Details**:
   - Extract facts: a (meeting time), c (nights), d (arrival time), e (first visit), b (intercity leg), f (travelers).
   - For this trip: a = true (08:59 meeting), c = true (3 nights), d = false (21:59 arrival), e = false (visited before), b = false (intercity coach), f = true (2 travelers).

2. **Evaluate Conditions in Order**:
   - **Condition a**: True (meeting starts before 09:00). If this condition maps to a hotel, select it.
   - **Condition c**: True (3 consecutive nights). If this condition maps to a hotel, select it.
   - **Condition d**: False (arrival before 22:00).
   - **Condition e**: False (not first visit).
   - **Condition b**: False (intercity coach, not train).
   - **Condition f**: True (2 travelers), but this is not a standalone condition.

3. **Map to Hotel**:
   - Based on **HT-ht05-h09**, if condition **a** is true, select **Songting Hotel**.
   - If **c** is true, **HT-ht05-h08** suggests **Yunbo Hotel** when **b** and **c** are true, but **b** is false here.
   - Since **a** is the first true condition, **Songting Hotel** is the correct choice.

4. **Default Fallback**:
   - Only if all conditions (a, c, d, e, b, f) are false, use the default (Yunbo Hotel). This is not the case here.

## Cautions
- Ensure conditions are evaluated in the exact order: a > c > d > e > b > f.
- Condition-to-hotel mappings are instance-specific and must be derived from the context or historical examples (e.g., **HT-ht05-h09**).
- Do not assume mappings not explicitly stated in the task or retrieved skills.
- If **a** is true, **Songting Hotel** is likely the correct choice based on **HT-ht05-h09**.

Current observations and environment feedback always override this skill.