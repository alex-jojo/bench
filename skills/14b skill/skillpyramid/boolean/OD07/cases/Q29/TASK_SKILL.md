# Promotion Determination via Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
1. Parse the order facts into variables a-f
2. Construct three conditions using unique combinations of the facts
3. Evaluate conditions in sequence, applying the first matching promotion
4. If no conditions match, apply the default promotion ("No promotion")

## Retrieved Lessons
- promotion-determination-abstract-pattern: Provides the core logic of evaluating conditions with facts
- promotion-determination-condition-ordering: Defines the prioritized evaluation approach
- OD-od07-h03: Highlights that conditions involving app placement (c) or subtotal ≥200 (d) take priority
- OD-od07-h17: Confirms that "CNY 20 off" is the default when no conditions match

## Execution Checklist
1. **Parse Facts**: 
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Member" (false)
   - c: order_channel = "App" (false)
   - d: merchandise_subtotal ≥ CNY 200 (true)
   - e: product_brands = "Includes a store-brand item" (true)
   - f: order_day = "Saturday/Sunday" (true)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if (a AND b AND c) → false (b and c are false)
   - **Condition 2**: Check if (d AND e) → true (d and e are true)
   - **Condition 3**: Check if (e AND f) → true (e and f are true)

3. **Apply Promotion**:
   - If Condition 1 matches: Apply "CNY 20 off"
   - If Condition 2 matches: Apply "CNY 20 off"
   - If Condition 3 matches: Apply "Free shipping"
   - If no conditions match: Apply default "No promotion"

4. **Final Decision**: 
   - Condition 2 is the first matching condition, so apply "CNY 20 off"

## Cautions
- Conditions must use each fact exactly once across all three conditions
- Order of evaluation is critical for correct result
- Default promotion applies only when all conditions fail
- If conditions involve (a AND e AND f), "Double points" might be applicable, but this requires explicit mapping not confirmed in the data
- The exact mapping of conditions to promotions (e.g., which condition corresponds to which label) is not fully specified in the retrieved data

Current observations and environment feedback always override this skill.