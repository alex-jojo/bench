# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rule-based classification of promotions using structured order facts (a-f) with prioritized conditions

## Possible Strategies
Evaluate three prioritized conditions using structured facts (a-f), applying the first matching condition; default to "No promotion" if all fail

## Retrieved Lessons
- promotion-condition-evaluation-framework: Provides the hierarchical structure for evaluating conditions using six binary facts (a-f) with three prioritized conditions and a default fallback
- OD-od08-h12: Highlights that conditions involving e (store-brand item) or f (weekend order) may trigger "Free shipping"
- OD-od08-h01: Demonstrates that combinations like c (app) + e (store-brand) can trigger "CNY 20 off"
- OD-od08-h06: Shows that d (subtotal ≥ 200) + e (store-brand) can trigger "Free shipping"
- OD-od08-h07: Confirms that d (subtotal ≥ 200) + e (store-brand) takes priority over other conditions
- OD-od08-h09: Illustrates that a (first order) + b (member) can trigger "Double points"

## Execution Checklist
1. **Check Condition 1**: Is (a AND b) true? 
   - a: First order? False (prior orders = 2)
   - b: Member status? False ("Regular customer")
   - Condition 1: False

2. **Check Condition 2**: Is (c AND d) true?
   - c: App order? True
   - d: Subtotal ≥ 200 CNY? False (86 CNY)
   - Condition 2: False

3. **Check Condition 3**: Is (e OR f) true?
   - e: Store-brand item? False ("Third-party brands only")
   - f: Weekend order? False ("Wednesday")
   - Condition 3: False

4. **Apply Default**: Since all conditions are false, apply "No promotion"

## Cautions
- Requires precise mapping of facts to conditions, which may vary between instances
- Conditions must be evaluated in the specified order; later conditions cannot override earlier matches
- Default promotion applies only when all three conditions are explicitly false
- Promotion labels must be one of: "Double points", "CNY 20 off", "Free shipping", or "No promotion"

Current observations and environment feedback always override this skill.