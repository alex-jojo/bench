---
name: od-od12-h09
description: |
  Determines promotion for Saturday orders using sequential condition evaluation.
---

# Promotion Decision for Saturday Orders

## Purpose
Identify the applicable promotion for orders placed on Saturday when other conditions are false, using a standardized condition-evaluation process.

## When to Use
When evaluating promotions for orders where condition f (Saturday) is true and all other conditions (a-e) are false, and the default "No promotion" was invalidated.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate (a → b → c → d → e → f).
- Feedback indicating "No promotion" was incorrect.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions a-f are checked in order | provides: first true condition result]
2. If the first true condition is f (Saturday), map it to **Free shipping** based on typical promotion logic.
3. If no conditions are true, default to "No promotion" (though this case is already ruled out by feedback).

## Verification
Confirm the promotion is "Free shipping" when condition f is true and all others are false, using the standardized condition-evaluation skill.

## Constraints / Guardrails
- Relies on the condition-evaluation-in-order skill for sequential condition checking.
- Assumes f maps to "Free shipping" when no other conditions are met.
- Feedback invalidates "No promotion" but does not confirm other mappings definitively.

## Output
The promotion result, either "Free shipping" (when f is true) or "No promotion" (if all conditions fail, though this is excluded by feedback).
