---
name: mx-mx06-h15
description: |
  Assign priority based on service failure, customer impact, and other conditions using shared logic.
---

# MX-MX06-H15 Priority Assignment

## Purpose
Determine email priority using shared service failure and customer impact logic, then evaluate additional conditions.

## When to Use
- Emails requiring priority assignment with service failure (a), customer impact (b), or no workaround (c)
- When deadline (d), executive (e), or urgent request (f) conditions need evaluation

## Inputs / Expected Context
- Email content with service failure, customer impact, no workaround, deadline, executive, or urgent request indicators
- Prior context from shared priority assignment logic

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: a or (b AND c) | provides: P0 assignment]
   - If P0 is assigned, finalize priority as **P0**
2. If P0 not assigned:
   - Check if deadline (d) is present → assign **P1**
   - Else if executive (e) is present → assign **P1**
   - Else if urgent request (f) is present → assign **P1**
   - Else assign **P2** as default

## Verification
Confirm P0 is assigned for service failure (a) or (b AND c), P1 for deadlines/executives/urgent requests, and P2 otherwise.

## Constraints / Guardrails
- **P0 overrides all other conditions** when triggered by service failure (a) or (b AND c)
- **(b AND c) must both be true** to trigger P0
- **Deadline (d) takes precedence over other conditions** for P1 assignment

## Output
Priority level (**P0**, **P1**, or **P2**) based on service failure, customer impact, and additional conditions
