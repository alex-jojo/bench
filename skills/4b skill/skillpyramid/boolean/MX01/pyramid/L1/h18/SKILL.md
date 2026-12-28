---
name: MX-mx01-h18
description: |
  Determine email priority based on sender role and condition evaluation for service failure scenarios.
---

# MX-mx01-h18: Service Failure Priority

## Purpose
Assign priority to emails reporting service failures with customer business impact.

## When to Use
- When an email reports a service failure (a = true) and the customer's business is affected (b = true).
- When the priority is determined by the first true condition (a, b, c) or sender role (e).

## Inputs / Expected Context
- Sender role (e): boolean (true if executive)
- Condition a: service failure (boolean)
- Condition b: customer affected (boolean)
- Condition c: no workaround (boolean)
- Condition d: deadline (boolean)
- Condition f: urgent request (boolean)

## Workflow
1. [reuse skill: email-priority-determination | when: sender role (e) or conditions (a, b, c, d, f) | provides: priority level]
2. The priority is determined by the first true condition (a → b → c) or sender role (e) override.

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.
- Validate that service failure (a) takes precedence over customer impact (b) in this scenario.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
