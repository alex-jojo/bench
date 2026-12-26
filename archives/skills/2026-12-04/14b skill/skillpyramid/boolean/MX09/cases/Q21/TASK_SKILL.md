# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions involving service status, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in this strict order:
1. Check if service failure (a), business impact (b), and no workaround (c) all apply → P0
2. Check if deadline (d) or executive sender (e) applies → P1
3. Check if urgent request (f) is explicitly made → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Establishes the hierarchy of conditions for priority assignment.
- **MX-mx09-h02**: Highlights that executive sender status (e) alone triggers P1 even without a deadline.
- **MX-mx09-h08**: Emphasizes that service status (a) must be explicitly confirmed as false to avoid P0.

## Execution Checklist
1. Parse email content to identify:
   - Service failure (a): "internal processing service is running normally" → a = false
   - Business impact (b): "customer has confirmed that their work is blocked" → b = true
   - Workaround availability (c): "workaround is available" → c = false
   - Deadline (d): "no delivery date or completion deadline" → d = false
   - Executive sender (e): "Chief Operating Officer" → e = true
   - Urgent request (f): "follow the usual schedule" → f = false

2. Apply condition hierarchy:
   - Condition 1 (a AND b AND c): false (a = false)
   - Condition 2 (d OR e): true (e = true) → assign P1
   - Stop evaluation after first true condition

## Cautions
- Executive sender status (e) must be explicitly confirmed from email metadata
- "Follow the usual schedule" language explicitly negates urgent request (f)
- Service status (a) must be explicitly confirmed as false to avoid P0
- Deadline (d) is only relevant if explicitly stated in email

Current observations and environment feedback always override this skill.