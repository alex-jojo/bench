# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using predefined conditions (a-f) in strict evaluation order.

## Possible Strategies
1. Check for **service failure + business impact + no workaround** (a AND b AND c) → P0
2. If not, check for **deadline OR executive sender OR urgent request** (d OR e OR f) → P1
3. Default to **P3** if no conditions apply

## Retrieved Lessons
- When a, b, and c are all true, assign P0 regardless of other factors (MX-mx04-h06)
- Deadlines (d) alone can trigger P1 even without executive sender (e) or urgent request (f) (MX-mx04-h09)
- Executive sender (e) and deadline (d) together reinforce P1 priority (mx-priority-evaluation-framework)

## Execution Checklist
1. **Check for P0 condition**:
   - Is service failure (a) reported? ❌ (Service is normal)
   - Is customer business affected (b)? ✅ (Work is blocked)
   - Is no workaround available (c)? ❌ (Workaround exists)
   - *Result*: P0 condition not met

2. **Check for P1 condition**:
   - Is a deadline stated (d)? ✅ (09:00 on November 10)
   - Is sender an executive (e)? ✅ (Chief Operating Officer)
   - Is urgent action requested (f)? ❌ (Follow usual schedule)
   - *Result*: Deadline (d) triggers P1

3. **Default to P3** if all conditions fail (not applicable here)

## Cautions
- Always evaluate conditions in strict order (P0 → P1 → P3)
- A false service failure (a) negates P0 even with business impact (b)
- Sender's request to follow usual schedule (¬f) overrides urgency from deadline (d) only if P0 condition is not met
- Workaround availability (c) directly negates P0 eligibility

Current observations and environment feedback always override this skill.