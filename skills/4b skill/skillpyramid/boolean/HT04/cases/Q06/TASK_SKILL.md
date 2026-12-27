# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's trip details, prioritizing the first true condition from the evaluated criteria.

## Possible Strategies
1. Evaluate the lead guest's arrival time, meeting schedule, intercity transport mode, and stay duration against the six conditions.
2. Use the shared condition-evaluation-hotel-selection skill to determine the first true condition and apply the corresponding hotel rule.
3. If all conditions are false, default to the fourth option.

## Retrieved Lessons
- **HT-ht04-h03**: Delegates hotel selection to the shared condition-evaluation-hotel-selection when the final intercity leg is a train (not applicable here).
- **HT-ht04-h07**: Selects Songting Hotel when condition a (meeting before 09:00) is true (not applicable here).
- **condition-evaluation-hotel-selection**: Evaluates conditions a-f in order, applying the first true condition's rule.

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 23:00 on the check-in date (satisfies condition d).
2. **Check meeting time**: The first meeting starts at 09:30 (satisfies condition a? No, 09:30 is after 09:00, so condition a is false).
3. **Check intercity transport**: The lead guest travels by flight (condition b is false).
4. **Check stay duration**: The stay is 3 consecutive nights (condition c is true).
5. **Check first visit**: The lead guest is visiting for the first time (condition e is true).
6. **Check trip size**: Only the lead guest is traveling (condition f is false).

**First true condition**: Condition c (3 consecutive nights) is true. Apply the rule for condition c.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d → e → f).
- Verify that the first true condition's rule is applied correctly.
- If all conditions are false, default to the fourth option (Qinglan Hotel).
- Always prioritize the first true condition, even if other conditions are also true.
- The shared condition-evaluation-hotel-selection skill must be used for accurate results.