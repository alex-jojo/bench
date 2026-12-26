# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchy of boolean conditions: service failure + business impact + no workaround → P0; deadline with executive or urgent request → P1; explicit urgent request → P2; default to P3.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if a (service failure) AND b (business impact) AND c (no workaround) → P0
2. If not, check if (d (deadline) AND e (executive sender)) OR (d AND f (urgent request)) → P1
3. If not, check if f (urgent request) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order**: Confirms P0 requires all three conditions (a+b+c) to be true. In this case, only a is true, so P0 does not apply.
- **Hierarchical-Email-Priority-Evaluation**: Confirms that (d AND e) triggers P1 even if f is false. Here, d (November 10 deadline) and e (executive sender) are both true.
- **MX-mx05-h04**: Demonstrates that (d AND e) without f maps to P1, not P0. This matches the current case where f is explicitly false.

## Execution Checklist
1. Parse email content to identify:
   - a: "internal processing service has failed" → TRUE
   - b: "customer's work is proceeding normally" → FALSE
   - c: "workaround is available" → FALSE
   - d: "delivery must be completed by 09:00 on November 10" → TRUE
   - e: "sender is Chief Operating Officer" → TRUE
   - f: "follow up on the usual schedule" → FALSE

2. Evaluate conditions in strict order:
   - Check if a AND b AND c → (TRUE AND FALSE AND FALSE) = FALSE
   - Check if (d AND e) OR (d AND f) → (TRUE AND TRUE) OR (TRUE AND FALSE) = TRUE
   - Assign P1 immediately upon meeting P1 condition

3. Final priority: P1

## Cautions
- Must strictly follow condition evaluation order (P0 → P1 → P2 → P3)
- Deadline parsing must match exact date/time format (e.g., "09:00 on November 10")
- Sender role verification required for executive status (e.g., "Chief Operating Officer")
- Explicit "urgent" or "immediate" language in email body is required for f = TRUE

Current observations and environment feedback always override this skill.