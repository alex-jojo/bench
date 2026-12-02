---
name: MX-mx11-h15
description: |
  Determines priority based on deadlines and executive urgency overrides
---

# Email Priority Determination

## Purpose
Sets email priority based on explicit deadlines or executive urgency overrides

## When to Use
- When an email contains a stated deadline (d: true)
- When an executive sender (e: true) requests urgent action (f: true) with no other conditions
- When standard priority rules (a, b, c, d) do not apply

## Inputs / Expected Context
- d: boolean (deadline present)
- e: boolean (executive sender)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)

## Workflow
1. If deadline (d) is true → set priority to P0
2. Else if (e and f) are true and (a, b, c, d) are all false → [reuse skill: executive-urgent-priority-override | when: executive urgency with no other conditions | provides: P2 override]
3. Else follow default priority rules (check a, b, c for P0)

## Verification
- Confirm d is true for P0
- Validate e and f are true with a, b, c, d false for P2 override
- Ensure default rules apply when neither condition is met

## Constraints / Guardrails
- Deadline (d) takes precedence over executive override
- Executive override only applies when no other conditions are present
- Default rules include checking service failure (a) and no workaround (c) for P0

## Output
P0 when deadline is present, P2 for executive urgency with no other conditions, or default priority otherwise
