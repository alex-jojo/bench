# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy using hierarchical condition checks.

## Possible Strategies
1. Check for service failure + business impact + no workaround → P0
2. Check for deadline or executive sender → P1
3. Check for urgent request → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Hierarchical evaluation of a+b+c → P0, d/e → P1, f → P2
- **MX-mx09-h08**: Deadline (d) triggers P2 when a is false but b/c are true
- **MX-mx09-h02**: Deadline (d) with no urgent request (¬f) → P1
- **MX-mx09-h13**: Urgent request (f) overrides deadlines unless business is unaffected

## Execution Checklist
1. **Check P0**: Verify if all three facts (a, b, c) are true:
   - a: Service failure (false in this email)
   - b: Business impact (true)
   - c: No workaround (true)
   - *Result*: a is false → skip to next condition

2. **Check P1**: Verify if d (deadline) or e (executive sender) is true:
   - d: Deadline (true: "delivery must be completed by 09:00 on November 10")
   - e: Executive sender (false: sender is Project Specialist)
   - *Result*: d is true → assign P1

3. **Check P2**: Verify if f (urgent request) is true:
   - f: "This is urgent. Please act immediately" → true
   - *Result*: Condition 2 (d) already triggered → P1 remains

4. **Default**: If none of the above apply → P3 (not needed here)

## Cautions
- Evaluation stops at the first true condition (P0 > P1 > P2 > P3)
- Urgent requests (f) only trigger P2 if higher conditions (a+b+c or d/e) are false
- Deadlines (d) override urgent requests (f) unless business is unaffected (b is false)
- Executive senders (e) only trigger P1 if no higher conditions are met

Current observations and environment feedback always override this skill.