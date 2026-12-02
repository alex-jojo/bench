---
name: mx08-h01
description: |
  Determines priority when executive sender (e) lacks urgent request (f) and no conditions a/b/c/d apply
---

# Priority Evaluation for Executive Emails

## Purpose
Evaluates priority for emails from executives without explicit urgent requests, using shared prioritization logic.

## When to Use
- When an executive (e) sends an email without an urgent request (f)
- When none of the conditions (a: service failure, b: customer impact, c: no workaround, d: deadline) apply

## Inputs / Expected Context
- Facts: e (executive sender), f (urgent request), a (service failure), b (customer impact), c (no workaround), d (deadline)

## Workflow
[reuse skill: evaluate-priority-conditions | when: email priority evaluation | provides: condition-based prioritization]

## Verification
- Confirm priority defaults to P3 when e is true, f is false, and all other conditions are false
- Validate that shared logic correctly identifies P3 as the default

## Constraints / Guardrails
- Executive status (e) only influences priority when earlier conditions (a/b/c/d) are false
- Must use the shared evaluation logic from evaluate-priority-conditions

## Output
- Priority level: P3 when e is true, f is false, and no other conditions apply
