# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email by sequentially evaluating conditions for service failures, deadlines, executive involvement, and urgency requests according to a predefined hierarchy.

## Possible Strategies
Evaluate three ordered conditions combining service failure (a), customer impact (b), workaround availability (c), deadlines (d), sender role (e), and urgency request (f) to determine priority. Default to P3 if no conditions apply.

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Sequential condition checks for priority classification, emphasizing explicit urgency (f) and executive involvement (e).
- **priority-evaluation-framework**: Hierarchical evaluation of service failure (a), deadlines (d), and sender role (e) with strict precedence rules.

## Execution Checklist
1. **Check Condition 1**: If **service failure (a)** AND **executive sender (e)** are both true → assign **P0**.
2. **Check Condition 2**: If **customer impact (b)** AND **no workaround (c)** are true, or **explicit urgency request (f)** is true → assign **P1**.
3. **Check Condition 3**: If **deadline stated (d)** is true → assign **P2**.
4. If none of the above conditions are met, assign **P3** as the default.

## Cautions
- Conditions must be evaluated in strict order; higher-priority conditions override lower ones.
- **Explicit urgency (f)** takes precedence over other factors unless constrained by sender directives.
- **Executive sender (e)** only influences priority when combined with urgency (f) or deadlines (d).
- **Deadline (d)** is always counted but may be overridden by higher conditions.

Current observations and environment feedback always override this skill.