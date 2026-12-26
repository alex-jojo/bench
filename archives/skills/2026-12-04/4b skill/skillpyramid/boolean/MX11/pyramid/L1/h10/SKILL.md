---
name: MX-mx11-h10
description: |
  Sets email priority based on customer impact and executive urgency override conditions, using a reusable priority override mechanism
---

# MX-mx11-h10

## Purpose
Sets email priority based on customer business impact and executive urgency override conditions, leveraging a reusable priority override mechanism

## When to Use
- Customer's business is affected (b: true)
- Executive sender (e: true) with urgent request (f: true) and no other conditions
- Deadline (d: true)
- No workaround (c: true)

## Inputs / Expected Context
- e: boolean (sender is executive)
- f: boolean (urgent request)
- a: boolean (service failure)
- b: boolean (customer impact)
- c: boolean (workaround)
- d: boolean (deadline)

## Workflow
1. [reuse skill: executive-urgent-priority-override | when: e and f are true and a, b, c, d are false | provides: priority override]
2. Else, if customer's business is affected (b: true), set priority to P1
3. Else, if deadline (d: true), set priority to P0
4. Else, if no workaround (c: true), set priority to P2
5. Else, set priority to P3

## Verification
- Confirm executive override conditions (e, f true; a, b, c, d false)
- Validate customer impact (b) and deadline (d) status
- Check for workaround (c) availability
- Ensure priority follows the defined hierarchy

## Constraints / Guardrails
- Executive override only applies when no other conditions are met
- Customer impact (b) takes precedence over other conditions
- Deadline (d) overrides all other factors
- No workaround (c) sets priority to P2 when not overridden
- Default priority is P3 when no conditions are met

## Output
P0 (highest), P1, P2, or P3 based on the defined priority rules
