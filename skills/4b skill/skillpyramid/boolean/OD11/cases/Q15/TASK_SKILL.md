# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on membership, app usage, subtotal, store-brand items, and order day.

## Possible Strategies
Evaluate conditions in order of priority: member/app usage, store-brand subtotal, and weekend placement. Apply first matching condition or default to "No promotion".

## Retrieved Lessons
- **cny-20-off-store-brand**: Applies "CNY 20 off" when subtotal ≥ CNY 200 and includes a store-brand item.
- **OD-od11-h01**: Checks conditions in order: (d and e) → (b and c) → (f) → default.
- **OD-od11-h18**: Prioritizes "Double points" for members with app usage, then "CNY 20 off" for store-brand items.

## Execution Checklist
1. **Check membership and app usage**:  
   - `b` (Membership status is "Member") = true  
   - `c` (Order placed via app) = false (order placed via Website)  
   - **Result**: `b and c` = false → skip "Double points".

2. **Check store-brand subtotal**:  
   - `d` (Subtotal ≥ CNY 200) = true (218 CNY)  
   - `e` (Store-brand item) = true  
   - **Result**: `d and e` = true → apply "CNY 20 off".

3. **Check weekend placement**:  
   - `f` (Order placed on weekend) = true (Saturday)  
   - **Result**: Not evaluated since earlier condition is true.

## Cautions
- Always evaluate conditions in strict order: (d and e) > (b and c) > (f).  
- "CNY 20 off" takes precedence over "Free shipping" if both conditions are met.  
- Environment feedback always overrides this skill.  

Current observations and environment feedback always override this skill.