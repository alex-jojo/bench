---
name: executive-urgent-priority-override
description: |
  Determines priority override for executive urgency (e and f true) when no service failure (a), customer impact (b), workaround (c), or deadline (d) applies, setting priority to P2
---

# Executive Urgent Priority Override

## Purpose
Sets email priority to P2 when an executive sender (e) requests urgent action (f) and no other conditions (a, b, c, d) are met.

## When to Use
- Sender is executive (e: true)
- Explicit urgent request (f: true)
- No service failure (a: false)
- No customer impact (b: false)
- No workaround (c: false)
- No deadline (d: false)

## Inputs / Expected Context
- e: boolean (sender is executive)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)

## Workflow
1. Check if e and f are true
2. Verify a, b, c, d are all false
3. If conditions met, set priority to P2
4. Otherwise, follow default priority rules

## Verification
- Confirm e and f are true
- Validate a, b, c, d are false
- Ensure priority is P2 when conditions are met

## Constraints / Guardrails
- Only applies when a, b, c, d are all false
- Does not override other priority conditions
- Preserves original priority rules for other scenarios

## Output
P2 (medium urgency) when executive sender (e) and urgent request (f) are true with no other conditions
