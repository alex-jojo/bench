# Promotion Chooser Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
Evaluate three prioritized conditions in order:  
1. First order (a)  
2. Member (b) or store-brand item (e)  
3. Subtotal ≥200 (d) and weekend (f) or store-brand (e)  

Use retrieved lessons to map conditions to promotions:  
- b OR e → "CNY 20 off"  
- a AND b → "Double points"  
- d AND (f OR e) → "Free shipping"  

## Retrieved Lessons
- **OD-od12-h07**: Member (b) alone triggers "CNY 20 off" via b OR e.  
- **OD-od12-h17**: First-order member (a AND b) triggers "Double points".  
- **OD-od12-h13**: Conditions use AND logic (e.g., a AND c, b AND d, e AND f).  

## Execution Checklist
1. **Check first order (a)**:  
   - Fact: `prior_completed_orders = 2` → **False**.  
2. **Check member (b) OR store-brand (e)**:  
   - Facts: `membership_status = "Member"` (b = True), `product_brands = "Includes a store-brand item"` (e = True) → **True**.  
   - Apply **"CNY 20 off"** (via b OR e).  

## Cautions
- Conditions are evaluated in strict order.  
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.  
- If b OR e is true, "CNY 20 off" is the first valid condition.  
- "Double points" only applies if a AND b are both true.  
- "Free shipping" requires d AND (f OR e) to be true.  
- Current observations override this skill.