# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using six distinct facts.

## Possible Strategies
1. Map order attributes to facts (a-f)
2. Evaluate conditions in sequence using fact assignments
3. Apply the first true condition or default if none match

## Retrieved Lessons
- **promotion-evaluation-logic** provides the sequential evaluation framework where all six facts must be uniquely assigned across conditions.
- **OD-od07-h07** shows that when all facts are false, the default "No promotion" applies.
- **OD-od07-h09** demonstrates that "CNY 20 off" can be triggered by conditions involving weekend orders (f) even when store-brand items (e) are absent.
- **OD-od07-h03** confirms that "Free shipping" is applied when both store-brand items (e) and weekend orders (f) are true.

## Execution Checklist
1. **Map facts**:
   - a = false (prior orders = 2)
   - b = false (Regular customer ≠ Member)
   - c = true (order_channel = App)
   - d = false (subtotal = 86 < 200)
   - e = true (Includes store-brand item)
   - f = true (order_day = Saturday)

2. **Evaluate conditions in sequence**:
   - **Condition 1**: If (e AND f) → "Free shipping" (from OD-od07-h03)
   - **Condition 2**: If (b AND d) → "Free shipping" (from OD-od07-h18)
   - **Condition 3**: If (c AND (e OR f)) → "CNY 20 off" (from OD-od07-h09)

3. **Apply first true condition**:
   - Condition 1 is true (e and f both true) → "Free shipping" applies

4. **Default**:
   - Only applies if all conditions are false (none match in this case)

## Cautions
- Conditions must be evaluated in the specified order (Condition 1 > Condition 2 > Condition 3)
- Each of the six facts (a-f) must be used exactly once across conditions
- The exact structure of conditions is inferred from historical data, not explicitly defined
- "No promotion" only applies when all three conditions are false

Current observations and environment feedback always override this skill.