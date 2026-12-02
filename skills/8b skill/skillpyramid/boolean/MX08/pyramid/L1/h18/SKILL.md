---
name: MX-mx08-h18
description: |
  Corrects incorrect P3 label by enforcing P1 when b AND c conditions are met
---

# Priority Correction for Blocked Work with No Workaround

## Purpose
Enforces P1 priority when customer work is blocked (b) and no workaround exists (c), overriding default P3.

## When to Use
- When an email meets both b (customer impact) and c (no workaround) conditions
- When correcting incorrect P3 labeling for such cases

## Inputs / Expected Context
- Facts: b (customer's work is blocked), c (no workaround available)
- Reuse: evaluate-priority-conditions skill for full prioritization logic

## Workflow
[reuse skill: evaluate-priority-conditions | when: b AND c | provides: priority evaluation]
If the result is P1, confirm priority as P1. If incorrect (e.g., P3), override to P1.

## Verification
- Confirm P1 is assigned when both b and c are true
- Validate override from P3 to P1 for correct prioritization

## Constraints / Guardrails
- Only applies when b AND c are explicitly true
- Does not override other conditions that may trigger higher priorities (a, d, e, f)
- Must be used in conjunction with full prioritization logic

## Output
- Priority level: P1 for b AND c cases, otherwise follows evaluate-priority-conditions result
