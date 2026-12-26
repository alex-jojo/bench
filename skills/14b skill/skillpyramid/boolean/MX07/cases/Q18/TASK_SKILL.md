# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating three ordered conditions: service failure, business impact/deadline, and executive/urgent request.

## Possible Strategies
Evaluate conditions in strict order:
1. **P0**: Service failure (a) is true
2. **P1**: (Business impact + no workaround) OR deadline (d) is true
3. **P2**: Executive sender + urgent request (e AND f) is true
4. **Default (P3)**: None of the above conditions apply

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Defines P0-P3 mapping based on a strict evaluation hierarchy
- **MX-mx07-h08**: Confirms deadline (d) + business impact (b) with workaround availability results in P1
- **MX-mx07-h13**: Confirms deadline (d) + urgent request (f) triggers P0
- **MX-mx07-h04**: Confirms deadline (d) + no workaround (c) triggers P1
- **MX-mx07-h09**: Shows service failure (a) + business impact (b) + no workaround (c) + urgent request (f) with no deadline (¬d) and non-executive sender (¬e) results in P2

## Execution Checklist
1. **Check for service failure (a)**:
   - If true → Assign **P0**
2. **If a is false**, check for:
   - (Business impact (b) AND no workaround (c)) OR deadline (d)
   - If true → Assign **P1**
3. **If neither a nor P1 conditions are met**, check for:
   - Executive sender (e) AND urgent request (f)
   - If true → Assign **P2**
4. **Default**:
   - If none of the above apply → Assign **P3**

## Cautions
- Service failure (a) takes precedence over all other conditions
- Deadline (d) alone is sufficient for P1
- Executive sender (e) without urgent request (f) does not trigger P2
- Workaround availability (¬c) affects P1 evaluation
- The presence of a deadline (d) does not override a service failure (a)

Current observations and environment feedback always override this skill.