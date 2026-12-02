# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service status, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for executive override (e)
2. Check for urgency (f) with supporting factors
3. Check for critical failure (a + b + c)
4. Check for deadline (d)
5. Check for workaround availability (c)
6. Default to P3 if no conditions apply

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Conditions must be evaluated in strict sequence with higher-priority conditions overriding lower ones.
- **MX-mx01-h03**: Workaround availability (c) does not negate urgency (f) or deadlines (d) when business impact (b) is present.
- **MX-mx01-h04**: Deadlines (d) alone are insufficient for priority escalation unless paired with urgency (f) or executive sender (e).

## Execution Checklist
1. **Check for executive sender (e)**:
   - If true, assign **P0** immediately.
2. **Check for urgent request (f)**:
   - If true and paired with service failure (a), business impact (b), or deadline (d), assign **P0**.
   - If true without supporting factors, assign **P2**.
3. **Check for critical failure (a AND b AND c)**:
   - If all true, assign **P0**.
4. **Check for deadline (d)**:
   - If true and no higher conditions apply, assign **P1**.
5. **Check for workaround availability (c)**:
   - If true and no higher conditions apply, assign **P2**.
6. **Default**:
   - Assign **P3** if none of the above conditions apply.

## Cautions
- **Strict evaluation order**: Lower-priority conditions cannot override higher ones.
- **Executive override (e)** takes precedence over all other conditions.
- **Workaround availability (c)** is only relevant when no higher conditions apply.
- **Default to P3** only when all conditions are explicitly false.
- **Deadline (d)** alone is insufficient for priority escalation unless paired with urgency (f) or executive sender (e).

Current observations and environment feedback always override this skill.