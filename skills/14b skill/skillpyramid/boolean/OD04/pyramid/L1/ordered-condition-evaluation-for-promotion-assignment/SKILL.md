---
name: ordered-condition-evaluation-for-promotion-assignment
description: |
  Evaluate three fact-based conditions sequentially to select a promotion, with the first true condition overriding the default.
---

# Ordered Condition Evaluation for Promotion Assignment

## Purpose
Define a procedural schema for selecting promotions based on sequential evaluation of three fact-based conditions, with the first true condition overriding the default.

## When to Use
When determining promotions for orders based on a fixed priority of three conditions, each composed of specific fact combinations.

## Inputs / Expected Context
- A set of six binary facts (a-f) representing order attributes.
- Three predefined conditions, each a logical combination of facts (e.g., `a AND e`, `d AND e`, `c AND f`).
- A default promotion label ("No promotion").

## Workflow
1. **Evaluate Condition 1**: Check if the first condition (e.g., `a AND e`) is true. If yes, apply the corresponding promotion (e.g., "Double points").
2. **Evaluate Condition 2**: If Condition 1 is false, check the second condition (e.g., `d AND e`). If true, apply its promotion (e.g., "Free shipping").
3. **Evaluate Condition 3**: If Conditions 1–2 are false, check the third condition (e.g., `c AND f`). If true, apply its promotion (e.g., "CNY 20 off").
4. **Apply Default**: If all three conditions are false, use the default "No promotion".

## Verification
Confirm that the correct promotion was selected by verifying:
- The first true condition matches the applied promotion.
- All lower-priority conditions were evaluated after higher-priority ones.
- Default was used only when all conditions were false.

## Constraints / Guardrails
- Conditions must be checked in the predefined order.
- Each condition must be a valid logical combination of facts (e.g., AND/OR of 1–3 facts).
- Default is only used when no condition is met.

## Output
A promotion label selected based on the first true condition or the default.
