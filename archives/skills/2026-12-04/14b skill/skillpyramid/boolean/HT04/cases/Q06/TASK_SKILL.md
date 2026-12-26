# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a contract hotel by evaluating three ordered conditions (a, b, c) and their combinations with auxiliary facts (d, e, f) in sequence, choosing the first matching hotel from a fixed set of four options.

## Possible Strategies
Evaluate conditions in strict priority order (a → b → c). If all conditions fail, apply the default hotel selection. Use retrieved lessons to map conditions to hotels when available.

## Retrieved Lessons
- **ht-ht04-abstract-condition-eval**: Provides framework for ordered condition evaluation, emphasizing strict priority order (a → b → c) and fixed hotel options.
- **HT-ht04-h06**: Confirms that when condition **a** (meeting before 09:00) is true, **Hechuan Hotel** is selected.
- **HT-ht04-h13**: Indicates that when **a**, **b**, and **c** are all false, the **default** hotel is **Hechuan Hotel**.

## Execution Checklist
1. **Parse trip facts**:
   - a: Meeting starts strictly before 09:00 (false in this case: 09:30)
   - b: Final intercity leg is a train (false: flight + taxi)
   - c: Booking covers at least three consecutive nights (true: 3 nights)
   - d: Arrival at or after 22:00 (true: 23:00)
   - e: First visit to the city (true)
   - f: At least two people (false: only lead guest)

2. **Evaluate conditions in order**:
   - **Condition a**: False (meeting at 09:30)
   - **Condition b**: False (flight, not train)
   - **Condition c**: True (3 consecutive nights)

3. **Map first true condition to hotel**:
   - Based on **HT-ht04-h06** and **HT-ht04-h07**, **Hechuan Hotel** is selected when **a** is true. However, when **a** is false and **c** is true, **Qinglan Hotel** is likely the correct mapping (as **HT-ht04-h13** shows **Hechuan** as the default when all conditions fail).

4. **Apply default if needed**:
   - Not required here, as **c** is true.

## Cautions
- Ensure conditions are evaluated in strict priority order (a → b → c).
- Verify that all six facts (a-f) are uniquely assigned across conditions.
- Confirm that hotel mappings align with the specific instance rules (e.g., **c** → **Qinglan Hotel** in this scenario).

Current observations and environment feedback always override this skill.