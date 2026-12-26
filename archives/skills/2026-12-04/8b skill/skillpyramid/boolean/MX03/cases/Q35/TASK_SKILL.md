# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender authority.

## Possible Strategies
1. **Condition 1**: Check if (service failure + customer impact) or no workaround exists. This triggers **P0**.
2. **Condition 2**: If a deadline is explicitly stated, assign **P1**.
3. **Condition 3**: If the sender is an executive and urgent action is requested, assign **P2**.
4. **Default**: If all conditions fail, assign **P3**.

## Retrieved Lessons
- **MX-mx03-h10**: No workaround (c) triggers **P1**, but executive sender (e) without urgent request (f) does not elevate priority beyond **P1**.
- **MX-mx03-h15**: Service failure (a) and customer impact (b) directly map to **P0**, overriding other conditions.
- **MX-mx03-h16**: Service failure (a) alone triggers **P0**, regardless of other factors.
- **MX-mx03-h04**: No workaround (c) alone does not justify **P2** without urgent request (f).

## Execution Checklist
1. **Identify service failure (a)**: "internal processing service has failed" → **True**.
2. **Check customer impact (b)**: "customer's work is blocked" → **True**.
3. **Verify workaround (c)**: "workaround is available" → **False**.
4. **Detect deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**.
5. **Identify executive sender (e)**: "Chief Operating Officer" → **True**.
6. **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**.

## Cautions
- **Condition 1** (a AND b) OR c takes precedence over other conditions. Even with a deadline (d), **P0** applies if (a AND b) is true.
- **Deadline (d)** only elevates priority if prior conditions (a, b, c) are false.
- **Executive sender (e)** influences real-world prioritization but is not part of the formal conditions.

Current observations and environment feedback always override this skill.