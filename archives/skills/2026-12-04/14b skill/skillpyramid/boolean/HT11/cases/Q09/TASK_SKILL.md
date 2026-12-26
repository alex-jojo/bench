# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions (a-f) to determine the appropriate contract hotel for a business trip, with fallback to Qinglan Hotel if no conditions apply.

## Possible Strategies
1. Parse trip details for key facts (arrival time, meeting time, travel method, nights, visit status, group size)
2. Evaluate conditions in order (a → f), using lower-level mappings to determine hotel selection
3. Select the first true condition's mapped hotel, or default to Qinglan Hotel

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Conditions must be evaluated in order, with explicit mappings to hotels (e.g., a → Hechuan, d → Yunbo)
- **HT-ht11-h13**: When a (early meeting) is true, c (3+ nights) is true, and e (first visit) is false, Hechuan Hotel is correct
- **HT-ht11-h05**: When a is true, prioritize its mapped hotel (Qinglan) over other conditions

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in (true if 08:59)
   - If true, select hotel mapped to a (Hechuan Hotel based on HT-ht11-h13)
2. **Check condition b**: Lead guest arrived by train (true for conventional passenger train)
   - Only relevant if a is false
3. **Check condition c**: Booking covers 3+ consecutive nights (true for 3 nights)
   - Only relevant if a and b are false
4. **Check condition d**: Arrival at or after 22:00 on check-in date (false for 21:59)
   - Only relevant if a, b, c are false
5. **Check condition e**: First visit to city (false for returning guest)
   - Only relevant if a-d are false
6. **Check condition f**: At least two people on trip (false for solo traveler)
   - Only relevant if a-e are false
7. If all conditions false, select default: Qinglan Hotel

## Cautions
- Ensure conditions are evaluated strictly in order (a → f)
- Verify that each of the six facts (a-f) is used exactly once across conditions
- Confirm hotel mappings from lower-level skills when conditions are true
- Default to Qinglan Hotel only when all conditions explicitly evaluate to false

Current observations and environment feedback always override this skill.