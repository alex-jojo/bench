---
name: ht08-h19-hechuan-hotel
description: |
  Selects Hechuan Hotel when condition a is true via the standardized condition evaluation workflow
---

# HT-ht08-h19 - Hechuan Hotel Rule

## Purpose
Selects Hechuan Hotel when condition a (meeting before 09:00 the day after check-in) is true, using the standardized condition evaluation workflow.

## When to Use
- When condition a is explicitly met
- When evaluating hotel selection through the shared condition-checking process

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Output from the condition-evaluation-workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a, b, c are evaluated | provides: first true condition]
2. If the evaluation result is condition **a**, select **Hechuan Hotel**
3. If the evaluation result is not a, defer to other condition-specific rules

## Verification
- Confirm Hechuan Hotel is selected when condition a is true
- Ensure condition-evaluation-workflow is called first
- Validate no direct condition checks are performed in this skill

## Constraints / Guardrails
- Does not handle conditions b, c, or fallback logic
- Assumes condition-evaluation-workflow handles all condition checks
- Only applies to condition a mappings

## Output
- **Hechuan Hotel** when condition a is true
- Delegates to other skills for non-a conditions
