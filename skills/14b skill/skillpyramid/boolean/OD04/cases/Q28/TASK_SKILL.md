# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions using three ordered conditions derived from six binary facts (a-f) to select the first applicable promotion or default to "No promotion".

## Possible Strategies
Use the three-condition framework from retrieved skills, ensuring all six facts are used exactly once across conditions. Evaluate conditions in sequence and apply the first true condition's associated promotion.

## Retrieved Lessons
- **promotion-rule-evaluation**: Structured evaluation of three conditions using six facts to select the first applicable promotion.
- **promotion-evaluation-framework**: Ensures exclusive fact usage across conditions and ordered evaluation.
- **OD-od04-h17**: Suggests conditions might be (a AND b), (c AND e), (d AND f), with corresponding promotions "Double points", "CNY 20 off", "Free shipping".

## Execution Checklist
1. **Parse Facts**: Confirm the six facts (a-f) from the order data:
   - a: First order (true)
   - b: Membership is "Member" (false)
   - c: App order (true)
   - d: Subtotal ≥ CNY 200 (true)
   - e: Includes store-brand item (true)
   - f: Weekend order (true)
   
2. **Evaluate Conditions**:
   - **Condition 1**: (a AND b) → false (b is false)
   - **Condition 2**: (c AND e) → true (both true)
   - **Condition 3**: (d AND f) → true (both true)

3. **Apply Promotion**:
   - If Condition 1 is true → "Double points"
   - If Condition 2 is true → "CNY 20 off"
   - If Condition 3 is true → "Free shipping"
   - If all false → "No promotion"

4. **Select First True Condition**:
   - Condition 2 is true, so "CNY 20 off" applies.

## Cautions
- The exact mapping of conditions to promotions may vary, but retrieved skills suggest a likely order: "Double points", "CNY 20 off", "Free shipping".
- Ensure all six facts are used exactly once across conditions.
- The order of evaluation determines the outcome; prioritize checking conditions in sequence.

Current observations and environment feedback always override this skill.