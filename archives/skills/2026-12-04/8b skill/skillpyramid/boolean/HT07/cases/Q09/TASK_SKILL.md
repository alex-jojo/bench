# Hotel Selection Based on Travel Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel option based on the company's travel policy by evaluating conditions in strict priority order.

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true
2. Check if condition b (train arrival) is true
3. Check if condition c (three consecutive nights) is true
4. Check if condition d (arrival after 22:00) is true
5. Check if condition e (first visit) is true
6. Check if condition f (multiple travelers) is true
7. If all conditions are false, use the default option

## Retrieved Lessons
- Condition evaluation must follow strict priority order (a > b > c > d > e > f)
- Train arrival (b = true) selects Hechuan Hotel
- Arrival after 22:00 (d = true) overrides earlier conditions
- First visit status (e = true) affects condition evaluation
- Default option is used when no conditions apply

## Execution Checklist
- Check if the first meeting starts strictly before 09:00 (condition a) ❌ False (09:10)
- Verify the lead guest's intercity travel method (condition b) ❌ False (car)
- Confirm the booking covers three consecutive nights (condition c) ❌ False (2 nights)
- Compare arrival time to 22:00 cutoff (condition d) ✅ True (23:10)
- Determine if this is the lead guest's first visit (condition e) ✅ True (first visit)
- Check if multiple people are traveling (condition f) ❌ False (alone)

## Cautions
- Conditions must be evaluated in exact priority order
- Default applies only if all three conditions are false
- Arrival time cutoffs are local to destination
- First visit status (e) affects condition evaluation
- The lead guest's travel method determines condition b status

Current observations and environment feedback always override this skill.