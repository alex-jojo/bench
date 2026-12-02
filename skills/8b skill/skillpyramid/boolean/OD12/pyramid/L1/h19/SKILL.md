---
name: od-od12-h19
description: |
  Determines promotion for instance H19 using shared condition evaluation logic, confirming "No promotion" as the default when conditions b/c/d are unmet.
---

# Promotion Decision for Instance H19

## Purpose
Apply the "No promotion" default when conditions for "CNY 20 off" are not met, using shared evaluation logic.

## When to Use
When an order meets fact c (app placement) but fails all priority conditions (b > c > d) for "CNY 20 off".

## Inputs / Expected Context
- Fact c (app placement) = true
- Conditions b, d = false
- Feedback ruling out "Free shipping"

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b/c/d conditions | provides: promotion decision]
2. Confirm "No promotion" default applies when all conditions (b, c, d) are false.
3. Validate feedback rules out "Free shipping", preserving default selection.

## Verification
Ensure "No promotion" is selected when conditions b/c/d are unmet and feedback confirms incorrect submissions are ruled out.

## Constraints / Guardrails
- Only valid when fact c is true and other conditions are false
- Maintains original feedback handling for ruled-out options
- Relies on shared condition evaluation logic for consistency

## Output
Promotion label: "No promotion" (confirmed default)
