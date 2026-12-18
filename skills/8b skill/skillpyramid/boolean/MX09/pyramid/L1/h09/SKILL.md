---
name: mx-mx09-h09
description: |
  Skill for H09 with integrated executive/service failure priority check
---

# Skill for H09 (Revised)

## Purpose
Determine email priority using a shared executive/service failure trigger and original conditions.

## When to Use
- Emails requiring priority assessment based on service failure, executive sender, or urgent requests

## Inputs / Expected Context
- Email content analysis
- Sender role identification
- Workaround availability
- Deadlines or urgency indicators

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0]
   - If sender is executive (e) or service failure (a) is reported, assign **P0**
2. If Condition 1 is false: Check if (a AND b) OR c
   - If true, assign **P3** (service failure + no workaround)
3. If Condition 1 is false and no P0 trigger: Check for deadline (d), executive (e), or urgent request (f)
   - If any are true, assign **P2** or **P1** accordingly
4. Default to **P3** if no conditions are met

## Verification
- Confirm P0 assignment for executive senders or service failures
- Validate P3 for service failures with no workaround
- Ensure proper priority escalation for deadlines/urgency

## Constraints / Guardrails
- Maintains original Condition 1 priority over non-P0 factors
- Preserves original P3 default when no conditions apply
- Does not override explicit deadlines (d) or urgent requests (f) when both conditions are true

## Output
- **P0** for executive senders or service failures
- **P3** for service failures with no workaround
- **P1/P2** for urgent requests/deadlines when applicable
- **P3** as default when no conditions apply
