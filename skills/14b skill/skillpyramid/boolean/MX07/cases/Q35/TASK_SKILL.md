# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical condition evaluation system.

## Possible Strategies
1. Check for service failure (a) → P0
2. Check for (business impact + no workaround) or deadline (d) → P1
3. Check for executive sender + urgent request (e AND f) → P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Evaluates conditions in strict order with service failure (a) as highest priority.
- **hierarchical-email-priority-rule-system**: Confirms service failure (a) overrides all other conditions.
- **MX-mx07-h13**: Demonstrates that deadline (d) + urgent request (f) can trigger P0 when service failure (a) is also present.

## Execution Checklist
1. **Verify service failure (a)**:
   - Look for explicit mention of service failure in email body.
   - If true → Assign **P0** immediately.

2. **If a is false**, check for:
   - **(b AND c)** or **d** (deadline):
     - If true → Assign **P1**
     - If false, proceed

3. **If previous conditions are false**, check for:
   - **e (executive sender)** AND **f (urgent request)**:
     - If true → Assign **P2**
     - If false, proceed

4. **Default to P3** if none of the above conditions are met.

## Cautions
- Strictly follow condition evaluation order: a → (b+c or d) → (e+f)
- Workaround availability (¬c) negates business impact condition (b)
- Executive sender (e) without urgent request (f) does not trigger P2
- Service failure (a) always takes precedence over deadlines (d) and urgency requests (f)

Current observations and environment feedback always override this skill.