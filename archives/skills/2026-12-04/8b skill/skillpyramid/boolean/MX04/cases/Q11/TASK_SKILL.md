# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender urgency according to organizational policy.

## Possible Strategies
Evaluate conditions in priority order: 
1. Check for explicit urgent request (f) 
2. Check for stated deadline (d) 
3. Check for customer impact + no workaround (b AND c)
Default to P3 if all conditions are false.

## Retrieved Lessons
- Urgent requests (f) directly trigger P0 regardless of other factors
- Deadlines (d) map to P2 but are secondary to urgent requests
- Service failures (a) and customer impact (b) only trigger P0 when combined with no workaround (c)
- Executive senders (e) do not override condition order

## Execution Checklist
1. **Check for urgent request (f)**: 
   - Look for phrases like "urgent", "immediate action", "reply as soon as possible"
   - This email contains "This is urgent. Please act immediately..." → **f = true**

2. **Check for deadline (d)**: 
   - Look for explicit completion dates or time-sensitive language
   - This email states "We have not agreed on a delivery date..." → **d = false**

3. **Check for customer impact + no workaround (b AND c)**: 
   - Verify customer business impact (b) and lack of workaround (c)
   - Customer work is unaffected (b = false) and workaround exists (c = false) → **b AND c = false**

4. **Apply priority mapping**:
   - First true condition is **f = true** → **P0**

## Cautions
- Always prioritize **f (urgent request)** over other conditions
- Verify the exact condition order from organizational policy
- Do not assume deadlines override urgent requests
- Confirm customer impact (b) and workaround status (c) explicitly

Current observations and environment feedback always override this skill.