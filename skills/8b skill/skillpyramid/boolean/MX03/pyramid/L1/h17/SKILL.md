---
name: mx-mx03-h17
description: |
  Handles email priority evaluation with specific handling for deadline and urgent request co-occurrence
---

# Email Priority Evaluation with Deadline/Urgency Handling

## Purpose
Evaluates email priority using the shared condition-evaluation-priority skill with specific guidance for cases where both deadline (d) and urgent request (f) conditions are true.

## When to Use
When determining email priority for messages containing both a deadline and an explicit urgent request, following organizational policy that assigns P1 in such cases.

## Inputs / Expected Context
- a (service failure)
- b (customer business affected)
- c (no workaround)
- d (deadline)
- e (executive sender)
- f (urgent request)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a-f are present | provides: priority level]
2. When both d (deadline) and f (urgent request) are true:
   - Follow the organizational policy of assigning P1, as this prioritizes deadline-based urgency over the default P0 for urgent requests alone
   - This overrides the general condition-evaluation-priority logic for this specific scenario

## Verification
Confirm priority is P1 when both d and f are true, and follows the shared logic otherwise. Validate that the reuse reference correctly delegates to the shared skill.

## Constraints / Guardrails
- Must use the condition-evaluation-priority skill as the primary evaluation mechanism
- The P1 override for d+f co-occurrence is instance-specific and must remain explicitly documented
- No other condition overrides are permitted beyond the specified d+f case

## Output
Priority level (P0, P1, P2, or P3) based on the first true condition, with P1 explicitly assigned for d+f co-occurrence
