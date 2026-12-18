# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the evaluation of ordered conditions and the first true condition encountered.

## Possible Strategies
1. Evaluate the three conditions in order, using the first true condition to determine the promotion.
2. If all three conditions are false, apply the default promotion.
3. Use the retrieved lessons to infer the most likely promotion based on the facts.

## Retrieved Lessons
- **OD-od06-h14**: When the only true condition is **e** (store-brand item), the promotion is **Free shipping**.
- **OD-od06-h11**: When **a** (first order) and **b** (member) are true, the promotion is **Double points**.
- **OD-od06-h18**: When **a**, **b**, **c**, and **d** are true, the promotion is not **Free shipping**.
- **OD-od06-h15**: When **d**, **e**, and **f** are true, the promotion is not **CNY 20 off**.

## Execution Checklist
1. **Identify True Facts**: 
   - **a** (first order): True
   - **b** (member): True
   - **c** (app): True
   - **d** (subtotal ≥200): False
   - **e** (store-brand item): True
   - **f** (Saturday): True
2. **Evaluate Conditions in Order**:
   - If **e** (store-brand item) is the first true condition, select **Free shipping**.
   - If **a** and **b** are the first true conditions, select **Double points**.
   - If **c** and **d** are the first true conditions, select **CNY 20 off**.
3. **Default**: If all conditions are false, select **No promotion**.

## Cautions
- The evaluation order of conditions is critical. Feedback only rules out submitted labels, so multiple possibilities may exist until confirmed.
- Ensure the conditions are evaluated in the correct order as per the task structure.
- If **e** (store-brand item) is true, it may override other conditions if evaluated first.

Current observations and environment feedback always override this skill.