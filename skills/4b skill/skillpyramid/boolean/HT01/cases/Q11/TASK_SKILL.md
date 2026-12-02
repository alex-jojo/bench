# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy, considering arrival time, meeting schedule, and other conditions.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If all are false, use the default. The default is determined by the lead guest's first visit status (e) and party size (f).

## Retrieved Lessons
- **HT-ht01-h12**: When all three conditions (a, b, c) are false, the default is Qinglan Hotel based on the lead guest's non-first-visit status (e) and party size (f).
- **HT-ht01-h08**: Condition a (meeting before 09:00) is false in this case.
- **HT-ht01-h17**: Train arrival (condition b) is false, so other conditions are evaluated.

## Execution Checklist
1. **Check condition a**: Meeting starts at 14:00 (after 09:00) → **a is false**.
2. **Check condition b**: Final intercity leg is a flight → **b is false**.
3. **Check condition c**: Booking covers one night → **c is false**.
4. **Check condition d**: Arrival at 20:40 (before 22:00) → **d is false**.
5. **Check condition e**: First visit → **e is true**.
6. **Check condition f**: 3 travelers → **f is true**.
7. **All three conditions (a, b, c) are false**: Use the default.
8. **Default selection**: Based on e (first visit) and f (party size). Since e is true and f is true, the default is **Qinglan Hotel**.

## Cautions
- Ensure all conditions are evaluated in order.
- Verify the lead guest's first visit status (e) and party size (f) when using the default.
- The default is determined by the remaining facts (d, e, f) when all three conditions (a, b, c) are false.
- Always prioritize the first true condition (a, b, c) over the default.