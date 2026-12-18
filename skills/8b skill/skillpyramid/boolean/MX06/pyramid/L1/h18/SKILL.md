---
name: mx-mx06-h18
description: |
  Handle priority assignment for emails with executive sender, deadlines, and urgent requests using shared service failure logic
---

# MX-mx06-h18 Priority Assignment

## Purpose
Determine email priority using shared service failure logic for P0, with additional handling for executive senders, deadlines, and urgent requests.

## When to Use
- Emails from executives (fact e)
- Emails with stated deadlines (fact d)
- Emails requiring urgent action (fact f)

## Inputs / Expected Context
- Email content with executive sender (e), deadline (d), or urgent language (f)
- Reuse of shared service failure priority logic from priority-assignment-service-failure

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure or customer impact with no workaround | provides: P0 assignment]
2. If P0 is returned from step 1, finalize priority as P0
3. If no P0 trigger:
   a. Check for deadline (d) and executive sender (e) → assign P1
   b. If urgent language (f) present → assign P2
   c. Default to P3 if no conditions met

## Verification
Confirm P0 is assigned for service failures or customer impact with no workaround. For other cases, verify P1 for executive deadlines, P2 for urgent requests, and P3 as default.

## Constraints / Guardrails
- Always use shared service failure logic first (step 1)
- Executive deadlines (d AND e) override urgent requests (f) for P1
- Urgent language (f) alone triggers P2
- Default to P3 if no conditions apply

## Output
Priority level (P0, P1, P2, or P3) based on service failure logic and additional urgency factors
