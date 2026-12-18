---
name: mx-mx10-h14
description: |
  Determines email priority for instance H14 by delegating to shared condition-evaluation logic
---

# Priority Determination for Instance H14

## Purpose
Determines email priority (P0-P3) for instance H14 by delegating to shared condition-evaluation logic.

## When to Use
- When assessing urgency for instance H14 emails
- When prioritizing tasks according to organizational policies

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. [reuse skill: condition-evaluation-for-priority-assignment | when: service failure reported | provides: structured priority mapping]
   - Delegates to shared logic that evaluates conditions in order (a → b → c → d → e → f)
   - Returns priority level (P0, P1, P2, or P3) based on first true condition

## Verification
- Confirm priority aligns with shared condition evaluation order
- Validate P0 when service failure (a) is explicitly reported

## Constraints / Guardrails
- Relies on strict condition ordering from shared skill
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
