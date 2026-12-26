# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel selection with policy constraints based on six predefined conditions (a, c, d, e, b, f) evaluated in a fixed priority order.

## Possible Strategies
Evaluate conditions in sequence: a (meeting time) > c (three-night stay) > d (arrival time) > e (first visit) > b (train arrival) > f (group size). Select the first true condition's mapped hotel; use default if all conditions are false.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Provides hierarchical evaluation framework
- hotel-selection-condition-framework: Defines ordered condition evaluation
- HT-ht05-h12: Maps policy facts to hotel selection logic
- HT-ht05-h17: Confirms condition `a` (early meeting) maps to Yunbo Hotel
- HT-ht05-h09: Highlights condition ordering precedence (a > b > c/d/e)

## Execution Checklist
1. **Check condition a**: Is the first meeting strictly before 09:00 on the morning after check-in?
   - In this case: Meeting starts at 08:30 → **True** → Select **Yunbo Hotel**
2. **If a is false**, check condition c: Is the stay at least three consecutive nights?
   - In this case: Stay is one night → **False**
3. **If c is false**, check condition d: Is arrival at or after 22:00 on check-in date?
   - In this case: Arrival at 19:30 → **False**
4. **If d is false**, check condition e: Is this the lead guest's first visit?
   - In this case: Yes → **True** (but only used if a/c/d are false)
5. **If e is false**, check condition b: Is the final intercity leg a train?
   - In this case: High-speed train → **True** (but only used if a/c/d/e are false)
6. **If all conditions are false**, use default hotel (Qinglan Hotel)

## Cautions
- Conditions must be evaluated in strict order (a > c > d > e > b > f)
- Hotel mappings are instance-specific and not explicitly defined in this task
- Default hotel (Qinglan) is only used when all conditions are false
- Ensure arrival times are interpreted correctly (22:00 on check-in date vs. next day)

Current observations and environment feedback always override this skill.