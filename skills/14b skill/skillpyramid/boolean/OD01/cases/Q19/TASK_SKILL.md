# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the first applicable promotion from four options ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions, each with unique fact combinations.

## Possible Strategies
Evaluate three ordered conditions in sequence using the six binary facts (a-f). Apply the first true condition and stop evaluation. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Provides abstract framework for evaluating promotion conditions in sequence.
- **OD-od01-h10**: Confirms that condition 1 is "a AND b" (first order + member) → "Double points".
- **OD-od01-h13**: Shows that condition 2 is "c AND d" (App order + subtotal ≥ CNY 200) → "CNY 20 off".
- **OD-od01-h09**: Suggests condition 3 is "e AND f" (store-brand item + weekend) → "Free shipping".

## Execution Checklist
1. **Check condition 1**: Is `a` (first order) AND `b` (member) true?  
   - In this case: `a = true` (prior orders = 0), `b = true` (member).  
   - **Result**: Condition 1 is true → Apply "Double points" and stop evaluation.

2. **If condition 1 is false**, check condition 2: Is `c` (App order) AND `d` (subtotal ≥ CNY 200) true?  
   - In this case: Not reached because condition 1 was true.

3. **If condition 2 is false**, check condition 3: Is `e` (store-brand item) AND `f` (weekend) true?  
   - In this case: Not reached because condition 1 was true.

4. **If all conditions are false**, apply default "No promotion".

## Cautions
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- Conditions must be evaluated in strict order (1 → 2 → 3).
- Do not assume promotion rules beyond the explicitly stated conditions.
- The default "No promotion" is only applied when all three conditions are explicitly false.

Current observations and environment feedback always override this skill.