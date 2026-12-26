# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-stage condition hierarchy based on service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency.

## Possible Strategies
Evaluate conditions in strict order:
1. Critical Failure: Check if service failure (a), business impact (b), and deadline (d) are all true → P0
2. Executive/Deadline Urgency: Check if sender is executive (e) or deadline (d) exists → P1
3. Urgent Request/Workaround: Check if urgent request (f) or no workaround (c) → P2
4. Default: Assign P3 if none apply

## Retrieved Lessons
- From **MX-mx10-h04**: Urgent requests (f) and no workaround (c) trigger P2 when higher conditions fail
- From **MX-mx10-h02**: Explicit urgency (f) with deadline (d) triggers P0, but deadline alone may trigger P1
- From **MX-mx10-h19**: Deadlines (d) alone can trigger P1 even with service failure if business impact (b) is absent
- From **MX-mx10-h06**: Business impact (b) with service failure (a) may still trigger P0 even with a workaround if customer is blocked

## Execution Checklist
1. Parse email for facts:
   - a = service failure (internal processing service status)
   - b = customer business affected (work blocked)
   - c = no workaround available
   - d = deadline stated
   - e = sender is executive
   - f = urgent action requested

2. Evaluate conditions in order:
   - If a ∧ b ∧ d → P0
   - Else if e ∨ d → P1
   - Else if f ∨ c → P2
   - Else → P3

3. Confirm:
   - The email explicitly states "customer work is blocked" (b = true)
   - "No workaround available" (c = true)
   - "This is urgent. Please act immediately" (f = true)
   - No deadline mentioned (d = false)
   - Sender is Project Specialist (e = false)

4. Apply logic:
   - a = false (service is normal)
   - Check P0 condition (a ∧ b ∧ d) → false
   - Check P1 condition (e ∨ d) → false
   - Check P2 condition (f ∨ c) → true (both f and c are true)
   - Assign P2

## Cautions
- Condition order is strict: Lower priority conditions must not override earlier conditions
- Deadlines (d) can trigger P1 or P0 depending on context
- Urgency (f) or no workaround (c) only apply if higher-stage conditions are false
- Sender role (e) may influence P1 but not override P0 conditions
- Always verify explicit mentions of service status, deadlines, and urgency requests

Current observations and environment feedback always override this skill.