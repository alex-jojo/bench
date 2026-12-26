---
name: PromotionBasedOnConditions
description: |
  Determines the applicable promotion by evaluating conditions in order, applying the first true condition's promotion, with a default if none are met.
---

# Promotion Based on Conditions

## Purpose
Evaluate a set of conditions in a specified order to determine the applicable promotion. The first true condition triggers its associated promotion; if none are true, the default promotion applies.

## When to Use
- When determining promotions based on customer order attributes and predefined condition priorities.
- When the order includes a subset of conditions (e.g., app placement, subtotal, store-brand items, or weekend purchase).

## Inputs / Expected Context
- A list of three conditions (selected from: a, c, d, e, f) in a specific evaluation order.
- A default promotion (e.g., "No promotion").
- The six facts (a, b, c, d, e, f) are each used exactly once across the three conditions.

## Workflow
1. **Evaluate Conditions in Order**: Check the three conditions sequentially.  
   - If **a AND c** is true → [reuse skill: OD-od08-h05 | when: a AND c | provides: "CNY 20 off"]  
   - Else if **c** is true → [reuse skill: OD-od08-h10 | when: c | provides: "CNY 20 off"]  
   - Else if **d** is true → [reuse skill: OD-od08-h17 | when: d | provides: "CNY 20 off"]  
   - Else if **e** is true → [reuse skill: OD-od08-h12 | when: e | provides: "Free shipping"]  
   - Else if **f** is true → [reuse skill: OD-od08-h18 | when: f | provides: "CNY 20 off"]  
2. **Default Handling**: If none of the three conditions are true, apply the default promotion ("No promotion").

## Verification
- Confirm the promotion matches the first true condition in the evaluation sequence.  
- Validate that the default is used only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order; no skipping or reordering.  
- Promotions are determined by the first true condition, not cumulative logic.  
- The default promotion is only applied when all conditions are false.

## Output
- The promotion applied to the order (e.g., "CNY 20 off", "Free shipping", or "No promotion").
