# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions derived from six binary facts (a-f).

## Possible Strategies
Evaluate conditions in sequence using the following mappings:
1. **Condition 1**: a (first order) AND b (member status) → "Double points"
2. **Condition 2**: c (app order) AND d (subtotal ≥ CNY 200) → "CNY 20 off"
3. **Condition 3**: e (store-brand item) AND f (weekend order) → "Free shipping"

## Retrieved Lessons
- **promotion-rule-evaluation**: Confirms that conditions must be evaluated in sequence using distinct fact combinations.
- **OD-od04-h17**: Demonstrates that conditions like "c AND e" can map to "CNY 20 off" when applicable.
- **OD-od04-h20**: Shows that combinations like "e AND f" can trigger "Free shipping" when all facts are true.

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (`a`) AND a "Member" (`b`)?  
   - If true → "Double points"
   - If false → Proceed
2. **Check Condition 2**: Was the order placed via app (`c`) AND subtotal ≥ CNY 200 (`d`)?  
   - If true → "CNY 20 off"
   - If false → Proceed
3. **Check Condition 3**: Does the order include a store-brand item (`e`) AND was placed on weekend (`f`)?  
   - If true → "Free shipping"
   - If false → Default to "No promotion"

## Cautions
- Ensure all six facts are used exactly once across conditions.
- The order of condition evaluation determines the outcome.
- If conditions are not explicitly defined, assume the above mapping based on retrieved skill patterns.
- Do not assume facts not present in the current observation (e.g., `a` is false in this case).

Current observations and environment feedback always override this skill.