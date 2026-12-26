# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions using ordered conditions composed of six binary facts (a-f) with a default fallback.

## Possible Strategies
1. Parse order facts into binary variables a-f
2. Evaluate conditions in predefined order, each being a logical expression of 1-3 facts
3. Apply the first true condition's promotion label
4. Use default "No promotion" if all conditions fail

## Retrieved Lessons
- **promotion-evaluation-logic**: Provides the core framework for evaluating promotions using ordered conditions with binary facts
- **OD-od03-h16**: Demonstrates fact mapping for app-based orders and store-brand items
- **OD-od03-h11**: Shows handling of order day and membership status combinations

## Execution Checklist
1. **Check Condition 1**: (c AND d) - Order via app (c = true) and subtotal ≥ CNY 200 (d = true) → "Free shipping"
2. **If Condition 1 fails**, check Condition 2: (e OR f) - Store-brand item (e = true) or weekend order (f = true) → "CNY 20 off"
3. **If Condition 2 fails**, check Condition 3: (a AND b) - First order (a = true) and membership status "Member" (b = true) → "Double points"
4. **If all conditions fail**, apply default "No promotion"

## Cautions
- Must ensure each of the six facts is used exactly once across conditions
- Order of condition evaluation is strictly sequential
- Default promotion must be explicitly defined and only used when all conditions fail

Current observations and environment feedback always override this skill.