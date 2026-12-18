# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by checking service failure, business impact, deadlines, executive involvement, and urgent requests using standardized conditions to assign P0-P3.

## Possible Strategies
1. Extract facts from the email: 
   - a = service failure? (False - service is normal)
   - b = business affected? (True - customer work blocked)
   - c = no workaround? (False - workaround available)
   - d = deadline stated? (True - November 10 at 09:00)
   - e = executive sender? (True - Chief Operating Officer)
   - f = urgent request? (False - "follow usual schedule")
2. Apply condition-priority-evaluation in order:
   - Condition 1: (a AND b) OR (d AND e) → (False AND True) OR (True AND True) = False OR True = **True** → P0
   - Conditions 2-3 are skipped due to condition 1 being true

## Retrieved Lessons
- mx-email-priority: Use (d AND e) for deadline + executive to trigger P0
- condition-priority-evaluation: Prioritize (d AND e) over other conditions when true
- mx-email-deadline-priority: Stated deadlines (even near-term) trigger P0 when combined with executive sender

## Execution Checklist
- Confirm sender role (e) is executive
- Verify deadline (d) is explicitly stated
- Check if (d AND e) is true
- Assign P0 if conditions met

## Cautions
- Do not assume deadline urgency without explicit statement
- Executive sender (e) alone does not trigger P0 without a deadline
- Always validate all six facts (a, b, c, d, e, f) are accounted for

Current observations and environment feedback always override this skill.