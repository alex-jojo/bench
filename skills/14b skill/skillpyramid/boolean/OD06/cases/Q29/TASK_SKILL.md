# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order using a prioritized condition hierarchy based on the six facts (a-f). The correct promotion is determined by the first matching condition in the ordered list.

## Possible Strategies
Use the shared condition evaluation framework to check three ordered conditions in priority sequence. Each condition uses unique facts (a-f) exactly once across all conditions. The default promotion is applied if no conditions match.

## Retrieved Lessons
- **OD-od06-h12**: Free shipping applies when merchandise subtotal ≥ CNY 200 (d) and order includes store-brand item (e)
- **od-od06-h16**: Free shipping applies when order includes store-brand item (e) and placed on weekend (f)
- **free-shipping-for-app-store-brand**: Free shipping applies when order is placed via app (c) and includes store-brand item (e)

## Execution Checklist
1. **Check Condition 1**: (d AND e) → "Free shipping" (merchandise subtotal ≥ CNY 200 and store-brand item present)
   - d = True (218 ≥ 200)
   - e = True (includes store-brand item)
   - Condition 1 is **true** → Apply "Free shipping" immediately

2. **Check Condition 2**: (b AND f) → "CNY 20 off" (Member status and weekend order)
   - b = False (Regular customer)
   - f = True (Saturday)
   - Condition 2 is **false** (skipped due to priority hierarchy)

3. **Check Condition 3**: (a AND c) → "Double points" (first order and app placement)
   - a = True (0 prior orders)
   - c = False (Website, not app)
   - Condition 3 is **false** (skipped due to priority hierarchy)

4. **Default**: "No promotion" if all conditions fail (not applicable here)

## Cautions
- Conditions must be evaluated in strict priority order (Condition 1 > Condition 2 > Condition 3)
- Membership status (b) and order channel (c) are not used in Condition 1 but may affect lower-priority conditions
- The six facts (a-f) are used exactly once across the three conditions

Current observations and environment feedback always override this skill.