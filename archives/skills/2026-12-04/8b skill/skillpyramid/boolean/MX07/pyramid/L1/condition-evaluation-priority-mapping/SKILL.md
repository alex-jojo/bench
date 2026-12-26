---
name: condition-evaluation-priority-mapping
description: |
  Abstract skill for determining email priority based on structured condition evaluation
---

## Purpose
Determine email priority by evaluating conditions in a fixed order to select the highest applicable priority level.

## When to Use
When prioritizing emails based on service failure, business impact, urgency, and other factors.

## Inputs / Expected Context
- Email content with facts a-f (service failure, business impact, no workaround, deadline, executive sender, urgent request)
- Priority levels P0-P3

## Workflow
1. Check condition **a** (service failure) → P0 if true
2. Else check **b** (business impact) → P1 if true
3. Else check **c** (no workaround) → P2 if true
4. Else check **d** (deadline) → P1 if true
5. Else check **e** (executive sender) → P2 if true
6. Else check **f** (urgent request) → P0 if true
7. Default to **P3** if all conditions are false

## Verification
- Confirm conditions are evaluated in order a → b → c → d → e → f
- Ensure P0 is assigned for a or f, P1 for b/d, P2 for c/e, and P3 as default

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- No condition overrides previous ones
- P0 is highest, P3 is lowest

## Output
Priority level (P0-P3) based on first true condition
