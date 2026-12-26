---
name: mx-mx11-h05-revised
description: |
  Prioritizes emails with executive sender and urgent request when standard conditions are not met, or when no workaround is available and sender is executive
---

# Email Priority Determination

## Purpose
Determines priority for emails based on executive sender (e), urgent request (f), service failure (a), customer impact (b), workaround (c), and deadline (d) conditions

## When to Use
- When executive sender (e) and urgent request (f) are true with no other conditions
- When no workaround (c) is available and sender is executive (e)
- When standard priority rules apply

## Inputs / Expected Context
- e: boolean (sender is executive)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e and f are true, and a, b, c, d are false | provides: P2]
2. If the above condition is not met, check if (c AND e) are true
3. If step 2 is true, set priority to P2
4. Otherwise, follow default priority rules

## Verification
- Confirm e and f are true with a, b, c, d false for executive-urgent-priority-override
- Validate (c AND e) condition for no workaround and executive sender
- Ensure priority is P2 when conditions are met

## Constraints / Guardrails
- Only applies when a, b, c, d are false for executive-urgent-priority-override
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P2 (medium urgency) when executive sender (e) and urgent request (f) are true with no other conditions, or when no workaround (c) is available and sender is executive (e)
