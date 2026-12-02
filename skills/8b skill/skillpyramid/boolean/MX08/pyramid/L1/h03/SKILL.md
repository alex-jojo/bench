---
name: MX-mx08-h03
description: |
  Determines email priority using shared condition evaluation logic
---

# Priority Evaluation for Executive Emails

## Purpose
Evaluates email priority for executive senders using shared condition logic to determine P0-P3.

## When to Use
- When prioritizing emails from executives (e = true)
- When determining priority based on service failure, customer impact, deadlines, and urgent requests

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
[reuse skill: evaluate-priority-conditions | when: "executive sender" | provides: "condition-based priority evaluation"]
Use the shared priority evaluation logic to determine the priority level based on the condition hierarchy:
1. Check if **a (service failure)** is true → P0
2. Else check if **b (customer impact) AND c (no workaround)** → P1
3. Else check if **d (deadline) OR e (executive) OR f (urgent request)** → P2
4. Default to P3 if all conditions are false

## Verification
- Confirm priority matches the first true condition in the ordered list
- Validate default P3 when all conditions are false for executive senders

## Constraints / Guardrails
- Relies on shared condition evaluation logic from evaluate-priority-conditions
- Executive (e) status takes precedence in condition evaluation
- Maintains strict condition order as defined in the shared skill

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation for executive senders
