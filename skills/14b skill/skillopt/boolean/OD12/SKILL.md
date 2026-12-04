

## Core Evaluation Logic
Always evaluate conditions in strict order: check condition 1 first, then condition 2, then condition 3. Stop at the first true condition and apply its corresponding promotion.

## Promotion Mapping Rules
Each condition maps to exactly one promotion:
- Condition 1 (first order) → "Double points"
- Condition 2 (subtotal ≥200 + store-brand item) → "CNY 20 off"
- Condition 3 (weekend order) → "Free shipping"
- Default → "No promotion"

## Fact-Condition Alignment
Conditions are constructed using these facts:
1. Condition 1: a (first order)
2. Condition 2: d (subtotal ≥200) AND e (store-brand item)
3. Condition 3: f (weekend order)

## Fact Usage Constraints
Each of the six facts (a-f) appears exactly once across the three conditions. Conditions may combine facts using AND/OR operators.
