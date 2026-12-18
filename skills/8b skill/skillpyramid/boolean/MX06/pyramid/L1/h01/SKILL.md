---
name: mx-mx06-h01
description: |
  Assign email priority using shared service failure logic for P0 and handle urgency/deadline conditions for P2.
---

# Priority Assignment with Shared Service Failure Logic

## Purpose
Assign email priority using shared service failure logic for P0 and handle urgency/deadline conditions for P2.

## When to Use
- Emails with service failure (a), customer impact (b) with no workaround (c), stated deadlines (d), or urgent requests (f)

## Inputs / Expected Context
- Email content with service failure, customer impact, deadlines, or urgent requests
- Reuse of shared service failure logic from priority-assignment-service-failure

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: a or (b AND c) | provides: P0 assignment]
   - If service failure (a) or customer impact (b) with no workaround (c) is detected, assign **P0**
2. If no P0 is assigned, check for stated deadline (d) and urgent request (f):
   - If both (d AND f) are true, assign **P2**
3. Default: If no conditions are met, follow standard priority evaluation

## Verification
Confirm:
- P0 is assigned for service failure (a) or (b AND c)
- P2 is assigned for (d AND f)
- No P0 is assigned without explicit service failure or confirmed customer impact with no workaround

## Constraints / Guardrails
- Service failure (a) and (b AND c) always override other conditions
- (d AND f) must both be true to trigger P2
- Do not assign P0 without explicit service failure or confirmed customer impact with no workaround

## Output
Priority level based on service failure (P0), urgency/deadline (P2), or standard evaluation
