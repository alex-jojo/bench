---
name: od-od08-h09
description: |
  **Skill:**
---

Evaluate promotion eligibility for first-time members placing non-app orders with low subtotal and no store-brand items.

# Evaluate Promotion for First-Time Member (Non-App Order)

## Purpose  
Determine the correct promotion for orders where the customer is a first-time member (a and b), placed via Website (¬c), with subtotal < CNY 200 (¬d) and no store-brand items (¬e).

## When to Use  
When processing an order with `prior_completed_orders=0`, `membership_status="Member"`, `order_channel="Website"`, `subtotal < CNY 200`, and `no_store_brand_items`.

## Inputs / Expected Context  
- Boolean facts: a (true), b (true), c (false), d (false), e (false), f (unknown)
- Three ordered conditions:  
  1. `a AND e`  
  2. `b AND d`  
  3. `c AND f`  
- Default promotion: "No promotion"

## Workflow  
[reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotion conditions | provides: promotion label]  
1. Pass the three conditions (`a AND e`, `b AND d`, `c AND f`) and the default "No promotion" to the shared evaluation logic.  
2. The shared skill will return the correct promotion label based on the first true condition or the default.

## Verification  
Confirm that the shared evaluation logic returns "No promotion" when all conditions are false (¬e, ¬d, ¬c, and f is irrelevant).

## Constraints / Guardrails  
- Conditions must use all six facts exactly once.  
- Order of conditions is critical: `a AND e` > `b AND d` > `c AND f`.  
- Default applies only when all conditions are false.

## Output  
Promotion label: "No promotion" (as confirmed by the shared evaluation logic).
