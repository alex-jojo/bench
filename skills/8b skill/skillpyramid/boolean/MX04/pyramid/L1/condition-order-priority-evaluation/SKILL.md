---
name: condition-order-priority-evaluation
description: |
  Determines email priority based on ordered condition checks for service failure, business impact, deadlines, and urgency.
---

# Condition-Order Priority Evaluation

## Purpose
Assigns priority levels (P0-P3) by evaluating conditions in sequence to determine the most urgent email classification.

## When to Use
- Emails requiring priority classification based on service failures, business impact, deadlines, or executive urgency
- Scenarios where conditions must be evaluated in a specific order to determine priority

## Inputs / Expected Context
- Email content with facts about service failure (a), business impact (b), workaround availability (c), deadlines (d), executive sender (e), and urgent requests (f)
- Priority levels P0 (most urgent) to P3 (least urgent)

## Workflow
1. **Check for service failure (a)**: If true, assign **P0** (highest priority)
2. **Check for business impact (b) and no workaround (c), or deadline (d)**: If true, assign **P1**
3. **Check for executive sender (e) or urgent request (f)**: If true, assign **P2**
4. **Default**: If all conditions are false, assign **P3** (lowest priority)

## Verification
- Confirm priority matches the first true condition in the evaluation order
- Validate that no higher-priority condition overrides lower ones
- Ensure default (P3) is used when no conditions apply

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b/c/d → e/f)
- No condition can override a higher-priority condition that was already true
- Deadline (d) and urgent request (f) are only considered if earlier conditions are false

## Output
- Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation sequence
