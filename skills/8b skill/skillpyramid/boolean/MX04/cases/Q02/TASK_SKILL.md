# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions and explicit urgency signals.

## Possible Strategies
1. Check for explicit urgent request (f) first - this triggers P0 immediately
2. If no urgent request, evaluate stated deadline (d) which maps to P2
3. If no deadline, check for business impact (b) and no workaround (c) together for P0
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **Urgent requests (f)** override all other conditions and trigger P0
- **Deadlines (d)** map to P2 when no urgent request is present
- **Service failure (a) + business impact (b) + no workaround (c)** combination triggers P0
- **Executive senders (e)** and **explicit urgency (f)** are prioritized in condition order

## Execution Checklist
- Verify if sender explicitly requests urgent/immediate action (f) - "This is urgent. Please act immediately" confirms f is true
- Check for stated deadline (d) - "delivery must be completed by 09:00 on November 10" confirms d is true
- Confirm service failure (a) - "internal processing service has failed" confirms a is true
- Check customer impact (b) - "customer has confirmed their work is proceeding normally" confirms b is false
- Verify workaround availability (c) - "no workaround available" confirms c is true
- Confirm sender role (e) - "Project Specialist" confirms e is false

## Cautions
- Always prioritize emails with explicit urgent requests (f) regardless of deadlines or service status
- The presence of a deadline (d) does not override urgent requests (f) in the priority hierarchy
- Verify all six facts (a-f) before final decision, as conditions may interact unexpectedly
- The policy explicitly prioritizes conditions in the order: f > d > (b AND c)

Current observations and environment feedback always override this skill.