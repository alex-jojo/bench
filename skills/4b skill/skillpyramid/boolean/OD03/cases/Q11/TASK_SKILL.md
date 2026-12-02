# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied to an order based on its attributes using a condition-evaluation framework.

## Possible Strategies
Evaluate three sequential conditions derived from order facts. The first true condition determines the promotion; otherwise, default to "No promotion".

## Retrieved Lessons
- **OD-od03-h16**: Applies "Double points" when a (first order), c (app placement), and e (store-brand item) are true.
- **OD-od03-h20**: Prioritizes store-brand items (e) over other conditions.
- **condition-based-promotion-hierarchy**: Ensures conditions are checked in strict order with a default fallback.

## Execution Checklist
1. **Check if the order is a first order (a)**: 
   - The customer has 0 prior completed orders (`prior_completed_orders=0`).
   - **True** in this case.

2. **Check if the customer is a member and placed via the app (b AND c)**:
   - Membership status is "Member" (`membership_status="Member"`) → **True**.
   - Order channel is "Website" → **False** (c is false).
   - **Condition fails** (b AND c is false).

3. **Check if subtotal meets threshold, includes store-brand, and placed on weekend (d AND e AND f)**:
   - Subtotal is 218 ≥ 200 → **True** (d).
   - Includes store-brand item → **True** (e).
   - Order placed on Saturday → **True** (f).
   - **Condition is true**.

## Cautions
- Ensure facts are evaluated in strict order: a → (b AND c) → (d AND e AND f).
- Avoid conflating overlapping conditions (e.g., store-brand item (e) may trigger multiple promotions but is prioritized per framework).
- If a is true, "Double points" is applied unless overridden by higher-priority conditions.

Current observations and environment feedback always override this skill.