# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions (a-f) in sequence to determine the first applicable promotion, using a default if no conditions match. This framework abstracts the common schema across all instance-specific promotion evaluation skills.

## Possible Strategies
Evaluate conditions in priority order using fact combinations. Apply the first true condition or default if all fail. Each of the six facts (a-f) must be used exactly once across conditions.

## Retrieved Lessons
- **promotion-condition-evaluation-framework**: Hierarchical promotion assignment using six structured facts with prioritized conditions
- **OD-od08-h06**: Fact combination patterns for promotion evaluation (d AND e → "Free shipping")
- **OD-od08-h12**: Prioritization of store-brand items and weekend orders for "Free shipping"

## Execution Checklist
1. **Parse Order Facts**:
   - a: First order (prior_completed_orders = 0) → **True**
   - b: Membership status = "Member" → **False** (Regular customer)
   - c: Order placed through the app → **True**
   - d: Merchandise subtotal ≥ CNY 200 → **True** (218 CNY)
   - e: Includes store-brand item → **True**
   - f: Order placed on Saturday/Sunday → **True**

2. **Evaluate Conditions in Priority Order**:
   - **Condition 1**: d AND e (subtotal ≥ 200 AND store-brand item) → **True**
   - **Condition 2**: e OR f (store-brand item OR weekend order) → **True**
   - **Condition 3**: c AND a (app order AND first order) → **True**

3. **Apply First Matching Promotion**:
   - Based on retrieved instances (e.g., OD-od08-h06, OD-od08-h14), the combination of d AND e triggers **"Free shipping"** as the first-matching condition.

4. **Default Fallback**:
   - If all conditions were false, apply **"No promotion"**.

## Cautions
- Ensure each fact is used exactly once across conditions.
- Maintain strict evaluation order of conditions.
- Correctly interpret membership status as "Member" vs "Regular customer".
- Conflicting retrieved skills (e.g., "CNY 20 off" vs "Free shipping" for d AND e) require prioritization based on explicit condition ordering.

Current observations and environment feedback always override this skill.