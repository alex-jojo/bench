---
name: mx-mx01-h16
description: |
  Sets default priority P3 when no workaround (c) exists and other urgent conditions are absent
---

## Purpose
Sets default priority P3 when no workaround (c) is present and no other urgent conditions apply

## When to Use
- When evaluating emails with no workaround (c) and no service failure (a), business impact (b), deadline (d), executive sender (e), or urgent request (f)

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
[reuse skill: condition-evaluation-priority | when: email priority evaluation | provides: ordered condition checking]
1. Evaluate conditions using the shared priority logic
2. If all conditions (f, d/e, a/b/c) are false and no workaround (c) exists:
   - Set priority to P3
3. Otherwise, use the result from the shared evaluation

## Verification
- Confirm priority level matches the shared evaluation logic
- Ensure P3 is only assigned when all conditions are false and no workaround exists

## Constraints / Guardrails
- Must strictly follow the shared condition evaluation order
- Cannot override the shared skill's priority assignment
- Only applies when no workaround (c) is explicitly present

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
