---
name: MX-mx03-h09
description: |
  Determine P2 priority for executive-led service failures without urgent requests, delegating P0 cases to shared rule.
---

# Executive-Led Service Failure P2 Priority Rule

## Purpose
Assign P2 priority when a service failure (a) with no workaround (c) affects no business (¬b), has no deadline (¬d), and involves an executive (e) without urgent request (¬f). Delegates P0 cases to shared rule.

## When to Use
When:
- a (service failure)
- c (no workaround)
- ¬b (no business impact)
- ¬d (no deadline)
- e (executive sender)
- ¬f (no urgent request)

## Inputs / Expected Context
- a (service failure)
- c (no workaround)
- ¬b (customer business unaffected)
- ¬d (no deadline)
- e (sender is executive)
- ¬f (no urgent request)

## Workflow
1. Check if the sender is an executive (e).
2. Check if the sender explicitly requests urgent action (f).
3. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]
4. If e is true but f is false, confirm no business impact (¬b), no deadline (¬d), and no workaround (c).
5. Assign P2 priority as default.

## Verification
- Confirm e is true and f is false.
- Validate ¬b, ¬d, and c are present.
- Ensure P2 is assigned without further evaluation.

## Constraints / Guardrails
- Only applies when e is true and f is false.
- Does not override P0 priority when e AND f are true.

## Output
P2 priority assigned for non-urgent executive-led service failures.
