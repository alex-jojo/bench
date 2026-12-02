# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the email's priority (P0-P3) based on service failure, business impact, urgency, and organizational policy.

## Possible Strategies
Evaluate conditions in order of urgency: 
1. **Service failure (a)** → P0
2. **Business impact (b) or no workaround (c)** → P1
3. **Deadline (d), executive sender (e), or urgent request (f)** → P2
Default to P3 if none apply.

## Retrieved Lessons
- **MX-mx07-h13**: Prioritize P0 for deadlines (d) or urgent requests (f). P1 for executives (e) or business impact (b). P2 for no workaround (c). Default P3.
- **MX-mx07-h16**: Business impact (b) directly triggers P0, overriding other factors.
- **MX-mx07-h10**: Business impact (b) with no deadline (d), executive (e), or urgent request (f) defaults to P1.
- **MX-mx07-h19**: No workaround (c) without service failure (a) triggers P1.

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**.
2. **Check business impact (b) or no workaround (c)**: "customer's work is blocked" (b) and "no workaround available" (c) → **True**.
3. **Check deadline (d), executive sender (e), or urgent request (f)**: No deadline (d), sender is executive (e), no urgent request (f) → **True** (e).
4. **Apply first true condition**: Condition 1 (a) is true → **P0**.

## Cautions
- Ensure all six facts (a-f) are evaluated exactly once.
- Avoid assumptions about missing facts (e.g., no explicit "urgent" phrasing).
- Use the first true condition without overriding later conditions.
- Verify urgency explicitly stated (f) or near deadlines (d) before defaulting to lower priorities.