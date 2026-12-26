# Determine Store Promotion Based on Order Details

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate an order's attributes against three priority conditions in sequence. The first matching condition determines the promotion; if none match, the default "No promotion" is applied.

## Possible Strategies
1. Check if the customer is a first-order (a).  
2. Check if the customer is a member (b) or the order includes a store-brand item (e).  
3. Check if the subtotal meets the threshold (d) and the order is placed on a weekend (f).  

## Retrieved Lessons
- **Condition prioritization**: First-order (a) is checked first, followed by member/store-brand (b OR e), then subtotal/weekend (d AND f).  
- **Member status**: A "Regular customer" (non-member) excludes the "Double points" promotion.  
- **Subtotal threshold**: A subtotal of ≥CNY 200 (d) is valid but only if paired with a weekend (f) for "Free shipping".  
- **Store-brand items**: Third-party brands (e) disqualify the "CNY 20 off" promotion.  

## Execution Checklist
1. **Check if the customer is a first-order (a)**:  
   - Fact: `prior_completed_orders = 2` → **False**.  

2. **Check if the customer is a member (b) or the order includes a store-brand item (e)**:  
   - Fact: `membership_status = "Regular customer"` → **False**.  
   - Fact: `product_brands = "Third-party brands only"` → **False**.  
   - **Result**: **False**.  

3. **Check if the subtotal meets the threshold (d) and the order is placed on a weekend (f)**:  
   - Fact: `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` → **True**.  
   - Fact: `order_day = "Wednesday"` → **False**.  
   - **Result**: **False**.  

## Cautions
- Ensure conditions are evaluated in strict order.  
- Verify that each fact is used exactly once across conditions.  
- Confirm that "No promotion" is only applied when all conditions fail.  
- If the order is placed via the app (c) or includes a store-brand item (e), these facts are used in subsequent conditions but do not override the priority order.  

Current observations and environment feedback always override this skill.