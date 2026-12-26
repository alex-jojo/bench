# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a structured condition hierarchy based on service failure, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate email content against three ordered conditions:
1. Check for critical failure (a) + business impact (b) + deadline (d) → P0
2. Check for executive sender (e) + deadline (d) → P1
3. Check for urgency request (f) + no workaround (c) → P2
Default to P3 if none apply

## Retrieved Lessons
- From MX-mx10-h04: A deadline (d) from an executive (e) triggers P1 even if customer is unaffected
- From MX-mx10-h06: Service failure (a) + business impact (b) may still trigger P0 even with workaround (¬c)
- From MX-mx10-h17: Executive + deadline combination may override other conditions
- From MX-mx10-h13: (b ∧ ¬c) triggers P1 even with service failure (a)
- From MX-mx10-h02: Urgency request (f) + deadline (d) triggers P0

## Execution Checklist
1. Parse email for six facts:
   - a = service failure reported
   - b = customer business affected
   - c = no workaround available
   - d = deadline stated
   - e = sender is executive
   - f = explicit urgency request

2. Evaluate conditions in order:
   - If (a AND b AND d) → P0
   - Else if (e AND d) → P1
   - Else if (f OR c) → P2
   - Else → P3

3. Special considerations:
   - "Follow usual schedule" explicitly makes f = false
   - Workaround availability (¬c) may not always negate P0 if customer is blocked
   - Executive sender (e) and deadline (d) combination may override lower conditions

## Cautions
- Must strictly follow condition evaluation order
- "No workaround" (c) is true only when explicitly stated
- Executive role (e) is limited to specific titles (e.g., "executive", "VP")
- Deadline (d) includes any stated completion date/time
- "Usual schedule" explicitly negates urgency request (f)

Current observations and environment feedback always override this skill.