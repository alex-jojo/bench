---
name: mx-mx03-h01
description: |
  Determines priority for emails with executive senders using condition-evaluation-priority
---

# MX-mx03-h01: Executive Sender Priority

## Purpose
Assigns priority to emails from executives (e) by delegating to the shared condition-evaluation-priority skill.

## When to Use
When evaluating emails from executives (e) where higher-priority conditions (a, b, c, d) are absent.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
[reuse skill: condition-evaluation-priority | when: e is true | provides: priority based on condition order]

## Verification
Confirm priority aligns with condition-evaluation-priority's logic: P0 for a, P1 for (b ∧ c) ∨ d, P2 for e ∨ f, and P3 otherwise.

## Constraints / Guardrails
- Only applies when e is true and higher-priority conditions (a, b, c, d) are false.
- Delegates to condition-evaluation-priority for consistent priority mapping.

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation order.
