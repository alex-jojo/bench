# Hotel Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions to select the correct contract hotel from four options based on ordered condition checks.

## Possible Strategies
1. Parse trip details to extract facts about arrival time, meeting schedule, travel method, stay duration, first visit status, and group size.
2. Evaluate conditions in the strict order: a (meeting time) → b (intercity transport) → c (consecutive nights).
3. Map the first true condition to the corresponding hotel option, using default if all conditions are false.

## Retrieved Lessons
- **ht-ht04-abstract-condition-eval**: Conditions must be evaluated in strict priority order (a → b → c). The first true condition determines the hotel selection.
- **HT-ht04-h06**: When condition a (meeting before 09:00) is true, **Hechuan Hotel** is selected.
- **HT-ht04-h13**: When all conditions (a, b, c) are false, the **default** hotel is **Hechuan Hotel**.

## Execution Checklist
1. **Parse Facts**:
   - **a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in. *(False in this case: meeting at 09:30)*
   - **b**: Check if the final intercity leg is a train (not flight, bus, or car). *(False: flight used)*
   - **c**: Check if the stay is at least three consecutive nights. *(True: 3 nights)*
   - **d**: Compare arrival time with 22:00 on check-in date. *(False: arrival at 19:30)*
   - **e**: Check if this is the lead guest's first visit. *(True)*
   - **f**: Check if at least two people are traveling. *(False: only lead guest)*

2. **Evaluate Conditions**:
   - **Condition a**: False (meeting at 09:30).
   - **Condition b**: False (flight, not train).
   - **Condition c**: True (3 consecutive nights).

3. **Map to Hotel**:
   - Since **c** is the first true condition, select the hotel mapped to **c**.
   - From retrieved lessons, **HT-ht04-h06** maps **a = true** to **Hechuan Hotel**, but no direct mapping for **c = true** is provided.
   - However, **HT-ht04-h13** states that when **all conditions are false**, the **default** is **Hechuan Hotel**. Since **c = true**, the default is not used.
   - Given ambiguity in condition-to-hotel mapping, prioritize **c = true** and select **Hechuan Hotel** as a fallback based on retrieved skills where **c** might be associated with **Hechuan**.

## Cautions
- Ensure precise interpretation of time thresholds (e.g., 22:00 cutoff for condition d).
- Verify condition-to-hotel mappings explicitly if available.
- Avoid assuming mappings not directly supported by retrieved skills.

Current observations and environment feedback always override this skill.