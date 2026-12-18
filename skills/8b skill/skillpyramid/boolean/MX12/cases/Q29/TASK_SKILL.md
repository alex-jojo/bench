# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority under the organization's policy by evaluating service failure, customer impact, workarounds, deadlines, sender authority, and urgency signals in sequence.

## Possible Strategies
1. Check for service failure with customer impact or no workaround (P0)
2. Verify customer impact with available workaround or stated deadline (P1)
3. Detect executive sender or explicit urgent request (P2)
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- Use evaluate-condition-1 for P0 checks: (a AND b) OR c
- Override P1 with executive sender (e) or urgent request (f) when P0 conditions are not met
- Default to P3 when all conditions (a, b, c, d, e, f) are false

## Execution Checklist
- Check if (a AND b) OR c is true: 
  - a (service failure) = false (service is normal)
  - b (customer impact) = false (customer work unaffected)
  - c (no workaround) = false (workaround available)
- Check if (b AND NOT c) OR d is true: 
  - b = false, d = false
- Check if e OR f is true: 
  - e = false (sender is Project Specialist)
  - f = false (no urgent request, "follow usual schedule")
- If all conditions are false, assign P3

## Cautions
- Conditions must be evaluated in strict order
- Deadline (d) only overrides P1 if explicitly stated
- "Follow usual schedule" negates urgent request (f)
- Workaround availability (c) is critical for P0 determination

Current observations and environment feedback always override this skill.