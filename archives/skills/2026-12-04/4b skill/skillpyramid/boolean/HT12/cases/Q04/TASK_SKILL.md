# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition from a set of business travel criteria, prioritizing condition a (meeting before 09:00), then b (train arrival), c (three-night stay), d (arrival after 22:00), e (first visit), and f (multiple travelers).

## Possible Strategies
1. Evaluate conditions in priority order: a → b → c → d → e → f.
2. Use the first true condition to determine the hotel.
3. Apply the corresponding hotel selection rule from the retrieved skills.

## Retrieved Lessons
- **ConditionEvaluator**: Evaluates conditions in priority order to select the first true condition.
- **HT-ht12-h09**: Selects Hechuan Hotel if condition a is true (meeting before 09:00).
- **HT-ht12-h12**: Selects Songting Hotel if condition a is true (meeting before 09:00).
- **HT-ht12-h15**: Selects Songting Hotel if condition b (train arrival) is true.
- **HT-ht12-h19**: Selects Songting Hotel if conditions d (arrival after 22:00) and c (three-night stay) are true, and f (multiple travelers) is false.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.
   - True (meeting at 08:59).
   - Apply HT-ht12-h09 or HT-ht12-h12 (conflicting results).
2. **Check condition b**: Lead guest arrives by train (false, as arrival is by coach).
3. **Check condition c**: Booking covers 3 consecutive nights (true).
4. **Check condition d**: Arrival at or after 22:00 (true).
5. **Check condition e**: First visit to destination (true).
6. **Check condition f**: At least two travelers (true).

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c → d → e → f).
- Conflicting rules (e.g., HT-ht12-h09 vs HT-ht12-h12 for condition a) require explicit prioritization.
- If condition a is true, the hotel selection depends on the retrieved skill with the highest priority.
- If no conditions are true, use the default hotel (Qinglan Hotel).

Current observations and environment feedback always override this skill.