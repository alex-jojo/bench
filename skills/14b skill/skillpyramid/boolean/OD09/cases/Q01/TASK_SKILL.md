# Promotion Assignment via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate three ordered conditions sequentially using the provided facts. Apply the first matching promotion, defaulting to "No promotion" if none match. Use the following inferred condition structure based on historical data:
- Condition 1: `d AND f` (merchandise subtotal ≥ CNY 200 AND weekend order) → "CNY 20 off"
- Condition 2: `a AND b` (first order AND membership) → "Double points"
- Condition 3: `c AND e` (app channel AND store-brand item) → "Free shipping"

## Retrieved Lessons
- From **OD-od09-h08**: When `d` (subtotal ≥ 200) and `f` (weekend) are true, "CNY 20 off" applies.
- From **OD-od09-h12**: When only `b` (membership) is true, "Double points" applies.
- From **OD-od09-h03**: When `a` (first order) and `d` (subtotal ≥ 200) are true, "CNY 20 off" applies.
- From **OD-od09-h13**: When `a`, `b`, and `f` are true, "CNY 20 off" applies.

## Execution Checklist
1. **Check Condition 1**: Verify if `d` (subtotal ≥ CNY 200) AND `f` (weekend order) are both true.
   - If true, apply **"CNY 20 off"**.
2. **Check Condition 2**: If Condition 1 is false, verify if `a` (first order) AND `b` (member) are both true.
   - If true, apply **"Double points"**.
3. **Check Condition 3**: If Conditions 1 and 2 are false, verify if `c` (app channel) AND `e` (store-brand item) are both true.
   - If true, apply **"Free shipping"**.
4. **Default**: If none of the above conditions are met, apply **"No promotion"**.

## Cautions
- Ensure each fact is used exactly once across all conditions.
- Evaluation order strictly determines the outcome; higher-priority conditions must be checked first.
- Do not assume conditions based on untested combinations (e.g., `b` alone might not always trigger "Double points" without other facts).
- The exact grouping of facts into conditions is inferred from historical examples and may vary in edge cases.

Current observations and environment feedback always override this skill.