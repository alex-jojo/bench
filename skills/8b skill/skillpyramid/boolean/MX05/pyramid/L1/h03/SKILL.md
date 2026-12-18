---
name: mx-mx05-h03
description: |
  Determines email priority based on conditions, reusing service failure check for P0 priority.
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by checking conditions in order, reusing a dedicated service failure check for P0 priority.

## When to Use
When assessing email priority under organizational policies with specific conditions.

## Inputs / Expected Context
- Email content with potential priority conditions (a, b, d, e, f)
- Access to service-failure-p0-trigger skill

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure detected | provides: P0 trigger]
2. If service failure (a) is confirmed, assign **P0** priority and exit.
3. Else, check if business impact (b) OR deadline (d) is true. If true, assign P0.
4. Else, check if sender is executive (e) OR urgent action requested (f). If true, assign P1.
5. Else, default to P3.

## Verification
Confirm priority is P0 when service failure (a) is detected, P1 for executives/urgent requests (e/f), and P3 otherwise. Validate service-failure-p0-trigger correctly overrides other conditions when (a) is true.

## Constraints / Guardrails
- Prioritizes service failure (a) as the highest condition via reused skill.
- Maintains original logic for other conditions (b, d, e, f).
- Requires service-failure-p0-trigger to be available for accurate P0 detection.

## Output
Priority level P0, P1, or P3 based on evaluated conditions
