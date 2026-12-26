---
name: ordered-promotion-evaluation-framework
description: |
  Abstract framework for determining promotions through sequential condition checks with fallback
---

# Ordered Promotion Evaluation Framework

## Purpose
Define the general methodology for selecting promotions by evaluating three ordered conditions in sequence, applying the first matching promotion, and using a default fallback when no conditions are met

## When to Use
When designing or analyzing promotion systems that require structured, condition-based promotion selection with explicit priority order

## Inputs / Expected Context
- Three distinct promotion conditions with unique fact combinations
- Defined promotion labels for each condition
- Default "No promotion" fallback rule
- Clear priority order for condition evaluation

## Workflow
1. Define three mutually exclusive promotion conditions with specific fact requirements
2. Establish strict evaluation order (Condition 1 → Condition 2 → Condition 3)
3. Evaluate conditions sequentially:
   a. Check if Condition 1's facts are true
   b. If true, apply associated promotion and stop evaluation
   c. If false, check Condition 2's facts
   d. If true, apply associated promotion and stop evaluation
   e. If false, check Condition 3's facts
   f. If true, apply associated promotion and stop evaluation
4. If all conditions are false, apply the default "No promotion" fallback

## Verification
Confirm that:
- Conditions are evaluated in the specified priority order
- The first true condition determines the promotion outcome
- No subsequent conditions are evaluated after a true condition is found
- Default is only applied when all conditions explicitly fail

## Constraints / Guardrails
- Conditions must be mutually exclusive in their fact requirements
- Evaluation must stop immediately after finding the first true condition
- Default promotion should only be used when all conditions are explicitly false
- Condition order determines promotion priority hierarchy

## Output
A promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") determined by the first true condition in the evaluation sequence, with strict adherence to condition priority and fallback rules
