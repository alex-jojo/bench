# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on a structured evaluation of six conditions (a-f) in a specific order, with each condition mapping to a specific hotel or the default.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. The first true condition determines the hotel selection. If all conditions are false, use the default hotel (Qinglan Hotel). Use the shared condition evaluation framework to ensure consistency.

## Retrieved Lessons
- **HT-ht12-h20**: Condition a (early meeting) maps to Songting Hotel.
- **HT-ht12-h14**: A 3-night stay (condition c) triggers hotel selection based on the shared evaluation.
- **ht-evaluate-conditions-in-order**: Enforces strict evaluation order (a → b → c → d → e → f) and default fallback.

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in? (False in this case, as the meeting starts at 09:00.)
2. **Check condition b**: Is the lead guest's final intercity leg a train? (False, as the arrival is by intercity coach.)
3. **Check condition c**: Does the booking cover at least three consecutive nights? (True, as the booking is for 3 nights.)
4. **Select hotel**: Based on the shared evaluation framework, the first true condition (c) determines the hotel. Condition c maps to **Hechuan Hotel** in this context.
5. **Validate**: Ensure no other conditions override this selection. Since condition c is the first true condition, no further checks are needed.

## Cautions
- Ensure accurate parsing of time values (e.g., 09:00 is not considered "before 09:00").
- Correctly classify intercity transport (e.g., coach ≠ train).
- Follow the strict evaluation order; skipping conditions may lead to incorrect mappings.
- The default hotel (Qinglan) is only used when all conditions are false.

Current observations and environment feedback always override this skill.