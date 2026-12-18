---
name: mx-mx05-h04
description: |
  Evaluates email priority based on conditions, reusing service failure check for P0.
---

# MX-MX05-H04 Priority Evaluation

## Purpose
Determines email priority by evaluating service failure, customer impact, deadlines, and sender status.

## When to Use
When assessing email priority with potential service failure (a), customer impact (b), deadlines (d), or executive senders (e).

## Inputs / Expected Context
- Email content with potential service failure (a), customer impact (b), deadlines (d), or executive sender (e)
- Feedback indicating priority level (P0/P1/P2/P3)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) is present | provides: P0 priority]
   - If service failure (a) is confirmed, assign P0 priority.
2. If no service failure (a), evaluate:
   - **Condition 1**: `(b OR c) AND (d OR e OR f)`
     - If true, assign P0.
   - **Condition 2**: `(b OR c) AND (d OR e)`
     - If true, assign P1.
   - **Condition 3**: `(b) AND (d OR e)`
     - If true, assign P2.
   - Default: Assign P3.

## Verification
Confirm priority assignment matches conditions:
- P0: Service failure (a) or (b/c) with (d/e/f)
- P1: (b/c) with (d/e)
- P2: (b) with (d/e)
- P3: None of the above

## Constraints / Guardrails
- Prioritizes service failure (a) as P0 override
- Follows feedback to adjust priority if conditions conflict
- Maintains original logic for non-service failure cases

## Output
Priority level (P0/P1/P2/P3) based on evaluated conditions
