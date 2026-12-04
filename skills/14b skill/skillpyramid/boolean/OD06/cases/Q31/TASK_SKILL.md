# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on six facts (a-f) and three ordered conditions, applying the first true condition or default if none apply.

## Possible Strategies
Use the shared condition evaluation framework with non-overlapping facts across three conditions. Check conditions in priority order and apply the first matching promotion label.

## Retrieved Lessons
- **OD-od06-h12**: Free shipping applies when merchandise subtotal ≥ CNY 200 **and** includes store-brand item (d AND e).
- **od-od06-h16**: Free shipping applies when order includes store-brand item **and** weekend placement (e AND f).
- **od-od06-h05**: Free shipping applies for members placing weekend orders (b AND f), with priority over other conditions.

## Execution Checklist
1. **Facts Evaluation**:
   - a: First order (prior_completed_orders = 0) → true
   - b: Membership is "Member" → true
   - c: Order placed via app → true
   - d: Subtotal < CNY 200 → false
   - e: Includes store-brand item → true
   - f: Order placed on Saturday → true

2. **Ordered Conditions**:
   - **Condition 1**: e AND f → "Free shipping" (uses e and f)
   - **Condition 2**: b AND d → "CNY 20 off" (uses b and d)
   - **Condition 3**: a AND c → "Double points" (uses a and c)

3. **Condition Checks**:
   - **Condition 1**: e (true) AND f (true) → "Free shipping" is triggered.
   - **Condition 2**: b (true) AND d (false) → fails.
   - **Condition 3**: a (true) AND c (true) → not evaluated since Condition 1 is true.

4. **Default**: "No promotion" only if all conditions fail.

## Cautions
- Conditions must use non-overlapping facts (each fact appears in exactly one condition).
- Priority order must be strictly followed; higher-priority conditions override lower ones.
- Default is applied **only if all three conditions are explicitly false**.

Current observations and environment feedback always override this skill.