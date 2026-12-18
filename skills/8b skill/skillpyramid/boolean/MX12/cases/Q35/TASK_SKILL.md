# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender authority under organizational policy.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) or no workaround (c) using shared evaluation
2. If P0 conditions not met, check for customer impact with workaround (b AND NOT c) for P1
3. If no higher priority, evaluate deadline (d), executive sender (e), or urgent request (f) for P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use evaluate-condition-1 for P0 checks: (a AND b) OR c
- Prioritize P0 over deadlines (d) and urgent requests (f)
- Executive sender (e) or urgent request (f) triggers P2 when no higher priority conditions exist
- Workaround availability (c) overrides customer impact (b) for P0 determination

## Execution Checklist
1. Check if (a AND b) OR c is true:
   - a = Service failure reported ("internal processing service has failed")
   - b = Customer's business affected ("customer has confirmed their work is blocked")
   - c = No workaround available ("workaround is available" → c is false)
   - Since (a AND b) is true, assign P0 immediately

2. If P0 not triggered, check (b AND NOT c) for P1:
   - b is true, c is false → (b AND NOT c) is true
   - However, since P0 conditions were already met, this step is skipped

3. If no higher priority, check for:
   - d = Deadline stated ("delivery must be completed by 09:00 on November 10")
   - e = Executive sender (Yue Lin is Chief Operating Officer)
   - f = Urgent request ("This is urgent. Please act immediately")
   - These would trigger P2, but P0 takes precedence

4. Default to P3 if no conditions apply

## Cautions
- Assumes email contains all required facts
- Prioritizes P0 over deadlines/urgent requests when service failure and customer impact exist
- Executive sender (e) only triggers P2 when no higher priority conditions are met
- Workaround availability (c) is critical for P0 determination

Current observations and environment feedback always override this skill.