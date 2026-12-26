---
name: email-priority-hierarchical-evaluation
description: |
  Determine email priority through a structured hierarchical evaluation of six factual conditions, assigning P0-P3 based on the first matching condition in strict order.
---

# Email Priority Hierarchical Evaluation

## Purpose
Evaluate email urgency by applying a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## When to Use
Use when determining email priority based on explicit factual conditions: service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgent request (f). Conditions are evaluated in a strict sequence where earlier matches override later ones.

## Inputs / Expected Context
- Email content with explicit mentions of service failures, deadlines, urgency requests, or executive senders
- Observations about business impact, workaround availability, and sender role

## Workflow
1. **P0**: Assign if **service failure (a)** and **business impact (b)** are both true (regardless of other factors)
2. **P1**: Assign if **deadline (d)** and **urgent request (f)** are both true (unless overridden by P0)
3. **P2**: Assign if **executive sender (e)** is true, or **business impact (b)** is true with **no workaround (c)**, or **deadline (d)** is true with **urgent request (f)** (unless overridden by P0/P1)
4. **P3**: Default priority if none of the above conditions are met

## Verification
- Confirm priority matches the first true condition in the hierarchy
- Validate against known test cases (e.g., H01-H20) to ensure consistency
- Ensure no higher-priority condition is overlooked due to missing facts

## Constraints / Guardrails
- Conditions are evaluated in strict order; earlier matches override later ones
- Executive status (e) and urgent request (f) combinations may trigger P2 but do not override P0/P1
- Workaround availability (c) affects business impact (b) evaluation for P2

## Output
Priority label (P0-P3) based on the evaluated conditions
