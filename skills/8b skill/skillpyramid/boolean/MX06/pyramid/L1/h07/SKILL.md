---
name: mx-mx06-h07
description: |
  Assign priority based on service failure, customer impact with no workaround, or executive sender/urgent request using shared logic for P0 assignment.
---

# Priority Assignment for MX-MX06-H07

## Purpose
Determine email priority by checking for service failure, customer impact with no workaround, or urgent sender/request using shared P0 logic.

## When to Use
- Emails requiring priority assignment based on service failure (a), customer impact with no workaround (b AND c), or urgent sender/request (e/f)

## Inputs / Expected Context
- Email content with service failure, customer impact, no workaround, executive sender, or urgent request indicators

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure or customer impact with no workaround | provides: P0 assignment]
   - If condition a (service failure) or b AND c (customer impact + no workaround) is true, assign **P0**
2. If not, check for condition c (no workaround) - assign **P2**
3. If c is false, check for condition e (executive sender) or f (urgent request) - assign **P1** if true
4. Default: If none of the above, assign **P3**

## Verification
Confirm:
- P0 for service failure or customer impact with no workaround
- P2 for no workaround without higher conditions
- P1 for executive sender/urgent request
- P3 for no priority conditions

## Constraints / Guardrails
- **Condition c (no workaround) always overrides lower conditions** when not part of a higher-priority condition
- **Executive sender (e) and urgent request (f) only override if part of higher-priority conditions**
- **Do not assign P0 unless a or b AND c are explicitly met**

## Output
Priority level (P0, P1, P2, or P3) based on condition evaluation
