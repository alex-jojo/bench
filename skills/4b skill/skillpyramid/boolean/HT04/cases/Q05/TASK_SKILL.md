# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's trip details, evaluating conditions a, b, c, and the default in order.

## Possible Strategies
Evaluate the lead guest's trip against the six conditions (a, b, c, d, e, f) in sequence. The first true condition determines the hotel, with the default applied if all are false. Conditions are prioritized as follows: a (meeting time), b (transportation mode), c (stay duration), and d (arrival time).

## Retrieved Lessons
- **HT-ht04-h03**: Train arrival triggers condition b, which delegates to shared evaluation.
- **HT-ht04-h07**: Early meeting (condition a) delegates to shared evaluation for consistent logic.
- **HT-ht04-h18**: Train arrival (condition b) delegates to shared evaluation.
- **HT-ht04-h16**: Condition a (early meeting) selects Songting Hotel via shared evaluation.

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 23:10, which is after 22:00 (condition d is true).
2. **Check meeting time**: The meeting starts at 08:20, which is before 09:00 (condition a is true).
3. **Check transportation mode**: The lead guest arrives by train (condition b is true).
4. **Check stay duration**: The booking covers 5 nights (condition c is true).
5. **Check first visit**: The lead guest has visited before (condition e is false).
6. **Check trip size**: The lead guest is alone (condition f is false).

**Apply conditions in order**:
- **Condition a (meeting before 09:00)** is true. This triggers the shared condition evaluation logic.
- The shared logic evaluates all conditions in sequence and applies the first true condition's rule.
- Since condition a is the first true condition, the hotel is selected based on condition a's rule.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d).
- Prioritize condition a if true, as it overrides other conditions.
- Confirm all six facts (a-f) are applied exactly once across the conditions.
- If all conditions are false, the default hotel (fourth option) is selected.
- The shared evaluation logic must follow the priority rules for condition evaluation.
- Always verify the selected hotel matches the first true condition's rule.