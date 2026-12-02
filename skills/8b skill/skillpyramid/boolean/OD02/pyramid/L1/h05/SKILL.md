---
name: od-od02-h05
description: |
  Determines promotion by evaluating conditions through the condition-evaluation-order skill and applying the first true condition's associated promotion.
---

# Promotion Determination

## Purpose
Identifies applicable promotions by evaluating conditions in a fixed priority sequence and applying the first true condition's promotion.

## When to Use
When determining promotions based on order characteristics and system rules.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions need evaluation | provides: first true condition]
2. Use the first true condition from step 1 to select the corresponding promotion:
   - d → "Free shipping"
   - e → "CNY 20 off"
   - f → "Double points"
   - a → "Double points"
   - b → "Double points"
   - c → "Double points"
3. If no conditions are true, apply "No promotion" default

## Verification
Confirm conditions are evaluated via the condition-evaluation-order skill. Validate promotion selection matches the first true condition's mapping.

## Constraints / Guardrails
- Must use condition-evaluation-order for condition checking
- Promotion mappings are fixed: d→"Free shipping", e→"CNY 20 off", others→"Double points"
- Requires all six facts to be available for complete evaluation
- Cannot modify condition prioritization or promotion mappings

## Output
Promotion label based on first true condition from condition-evaluation-order
