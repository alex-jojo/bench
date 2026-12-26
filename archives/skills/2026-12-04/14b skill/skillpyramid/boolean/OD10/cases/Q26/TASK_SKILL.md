# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification of promotions based on six boolean facts and three ordered conditions

## Possible Strategies
Evaluate three ordered conditions using the six boolean facts (a-f), selecting the first true condition or default if none apply. Conditions must use each fact exactly once across all three conditions.

## Retrieved Lessons
- **OD-od10-h15**: Confirmed that `a AND d` triggers "Double points" for first-time orders with ≥CNY200 subtotal
- **OD-od10-h03**: Confirmed that `e AND d` triggers "CNY 20 off" for orders with store-brand items and ≥CNY200 subtotal
- **OD-od10-h10**: Confirmed that `d` being false (subtotal < CNY200) triggers default "No promotion" even with other true facts

## Execution Checklist
1. **Check Condition 1**: Evaluate if `a AND d` (first order + ≥CNY200 subtotal). If true, apply "Double points"
2. **Check Condition 2**: Evaluate if `e AND d` (store-brand item + ≥CNY200 subtotal). If true, apply "CNY 20 off"
3. **Check Condition 3**: Evaluate if `c AND f` (app + weekend order). If true, apply "Free shipping"
4. **Apply Default**: If all conditions false, apply "No promotion"

## Cautions
- Conditions must use each of the six facts (a-f) exactly once across all three conditions
- Order of evaluation is critical - first true condition takes precedence
- "CNY 20 off" is not triggered by `a AND c AND e` (see OD-od10-h04)
- Default applies when subtotal < CNY200 (d is false) regardless of other true facts

Current observations and environment feedback always override this skill.