---
name: MX-mx12-h15
description: |
  Determines email priority using a shared logic skill for conditional evaluation.
---

# MX-mx12-h15

## Purpose
Assigns email priority using a standardized conditional evaluation process.

## When to Use
- Emails requiring priority determination based on service failure, customer impact, deadlines, or executive status
- Situations where a default priority (P3) applies when no higher conditions are met

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority determination]
The priority is determined by the first true condition among service failure (a), customer impact with no workaround (b AND c), or deadline with executive urgency (d AND e AND f). If none apply, the default priority (P3) is assigned.

## Verification
- Confirm the reuse reference correctly delegates to the priority determination logic
- Validate that the default priority (P3) is applied when no conditions are met
- Ensure the workflow adheres to the strict condition evaluation order

## Constraints / Guardrails
- The reuse reference must evaluate conditions in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
