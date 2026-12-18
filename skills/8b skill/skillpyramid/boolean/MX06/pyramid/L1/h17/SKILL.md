---
name: mx-mx06-h17
description: |
  Email priority assignment with executive urgency and deadline handling. Delegates to shared service failure priority logic.
---

# Email Priority Assignment for Executive Urgency

## Purpose
Assign priority based on executive sender, explicit urgent requests, and deadlines. Delegates to shared service failure priority logic for condition-specific checks.

## When to Use
- Emails from executives (e: true)
- Emails with explicit urgent requests (f: true)
- Emails containing deadlines (d: true)

## Inputs / Expected Context
- Email content from executive sender (e)
- Explicit urgent request (f)
- Stated deadline (d)
- Optional: Service failure (a) or customer impact with no workaround (b AND c)

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure or customer impact | provides: P0 assignment]
2. If P0 not assigned:
   - Check for executive sender (e) or explicit urgent request (f)
   - If e OR f is true: Assign P2
   - Else: Check for stated deadline (d) and assign P1
   - If no conditions met: Assign P3

## Verification
Confirm:
- P0 is assigned if service failure (a) or customer impact (b AND c) is detected
- P2 is assigned when executive (e) or urgent request (f) is present
- P1 is assigned for deadlines (d) without higher-priority conditions
- P3 is default for no urgent conditions

## Constraints / Guardrails
- Service failure (a) and customer impact (b AND c) always override other conditions
- Executive (e) and urgent request (f) take precedence over deadlines (d)
- Must delegate to shared priority logic for condition-specific checks

## Output
Priority level based on:
- P0: Service failure (a) or customer impact with no workaround (b AND c)
- P2: Executive sender (e) or explicit urgent request (f)
- P1: Stated deadline (d) without higher-priority conditions
- P3: No urgent conditions met
