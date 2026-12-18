---
name: mx-email-priority-check
description: |
  Determines email priority using executive urgency detection and other factors
---

# Email Priority Determination

## Purpose
Assigns priority levels based on urgency factors, reusing executive urgency detection logic

## When to Use
- Emails requiring priority classification
- Situations where executive involvement or urgent requests need special handling

## Inputs / Expected Context
- Email content analysis results
- Sender role information
- Urgency request indicators

## Workflow
1. [reuse skill: executive-urgency-check | when: email contains e or f | provides: P2 priority]
2. If executive urgency detected (P2), assign priority P2
3. Else, [reuse skill: mx-priority-check | when: no executive urgency | provides: remaining priority assessment]

## Verification
- Confirm P2 when executive sender (e) or urgent request (f)
- Validate P0 for b, c, f combination via mx-priority-check
- Ensure P3 default when no conditions apply

## Constraints / Guardrails
- Only applicable when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions
- Maintains original priority logic for non-urgent emails

## Output
Priority level P0, P1, P2, or P3
