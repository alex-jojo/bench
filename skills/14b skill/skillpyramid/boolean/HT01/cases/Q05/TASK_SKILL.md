# Hotel Selection Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel to book for a business trip based on the company's travel policy by evaluating conditions in priority order (a > d > e > c > b > f).

## Possible Strategies
Evaluate conditions in the specified priority order to identify the first true condition. Map this condition to the corresponding hotel using predefined rules from retrieved skills. If no conditions apply, use the default hotel selection.

## Retrieved Lessons
- **evaluate-conditions-for-hotel-selection**: Establishes the priority order (a > d > e > c > b > f) for evaluating conditions.
- **HT-ht01-h13** and **HT-ht01-h10**: Both map condition d (arrival ≥22:00) to different hotels (Qinglan and Hechuan), indicating that the specific hotel mapping depends on additional context.
- **HT-ht01-h16**: Maps condition b (train travel) and f (≥2 travelers) to Yunbo Hotel.
- **HT-ht01-h09** and **HT-ht01-h18**: Map combinations of conditions (c AND b, e AND b) to Qinglan Hotel.

## Execution Checklist
1. Parse trip details to identify the truth values of all six facts (a-f).
2. Evaluate conditions in the priority order (a > d > e > c > b > f) to find the first true condition.
3. Map the first true condition to its corresponding hotel:
   - If **a** is true (meeting before 09:00), no explicit hotel mapping exists in retrieved skills, so proceed to the default.
   - If **d** is true (arrival ≥22:00), check if the mapping to Qinglan or Hechuan Hotel applies based on additional context.
   - If **b** is true (train travel) and **f** is true (≥2 travelers), select Yunbo Hotel.
   - If **c** is true (≥3 nights) and **b** is true (train travel), select Qinglan Hotel.
   - If **e** is true (first visit) and **b** is true (train travel), select Qinglan Hotel.
4. If no conditions apply, use the default hotel selection (not explicitly defined in retrieved skills but implied to exist).

## Cautions
- Conditions must be evaluated strictly in the specified priority order.
- The mapping between conditions and hotels is not explicitly defined in the task description and relies on inferred rules from retrieved skills.
- The default hotel selection is only used when all three conditions are false, but its specific hotel is not provided in the task context.
- The retrieved skills do not provide a direct mapping for condition **a** (meeting before 09:00), which may require further clarification or a fallback rule.

Current observations and environment feedback always override this skill.