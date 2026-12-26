---
name: MX-mx08-h10
description: |
  Priority Determination with executive status evaluation
---

# Priority Determination

## Purpose
Determines email priority by evaluating sender executive status and urgent requests against condition hierarchy.

## When to Use
- When assessing email priority for executive senders with no workaround available
- When evaluating emails with executive sender (e) and no workaround (c) but no service failure (a) or customer impact (b)

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)

## Workflow
1. [reuse skill: evaluate-priority-conditions | when: a, b, c, d, e, f | provides: priority level]
2. Use output from evaluate-priority-conditions to determine final priority

## Verification
- Confirm priority matches evaluation of conditions a-d, e, and f in order
- Validate P2 when e and c are true without a or b

## Constraints / Guardrails
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Must use evaluate-priority-conditions for consistent condition evaluation

## Output
- Priority level: P0, P1, P2, or P3 based on condition evaluation
