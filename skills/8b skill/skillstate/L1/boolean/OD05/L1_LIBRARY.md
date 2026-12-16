# L1 Skill Library

## OD05-001

The skill determines the promotion based on the order's day, membership status, and subtotal. If the order is placed on a weekend (Saturday/Sunday), it qualifies for **Free shipping**. If not, and the customer is a member with a subtotal of at least CNY 200, they receive **Double points**. If none of these conditions apply, the default is **No promotion**. The incorrect submission of "CNY 20 off" suggests that this promotion is not triggered by the observed conditions.\

**Testable Condition:**\
If the order day is Saturday/Sunday (f) → **Free shipping**.\
Else, if membership status is "Member" (b) **and** subtotal ≥ CNY 200 (d) → **Double points**.\
Else → **No promotion**.\

This rule aligns with the observations where "CNY 20 off" was incorrect, as the valid promotions for the cases were "Free shipping" (for Saturday orders) and "Double points" (for members with a ≥CNY 200 subtotal).

## OD05-002

The skill is: If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d), then the promotion is "Double points". This rule aligns with the third input (e and d true, "Double points" correct) and excludes the first two inputs (e and d false, "Double points" incorrect). The fourth input (e and d true) would also trigger "Double points", but its correctness depends on additional context not provided. The rule prioritizes store-brand items and subtotal thresholds, overriding other conditions like membership or order day.

## OD05-003

The skill is to apply "CNY 20 off" when the merchandise subtotal before discounts (d) is at least CNY 200, and the order includes a store-brand item (e), and the customer is not a member (b is false). This rule is validated by the example where d and e are true, but the submitted "Free shipping" is incorrect, indicating the correct promotion aligns with d and e. The rejection of "Free shipping" suggests that the promotion for d and e is "CNY 20 off" or another option not involving free shipping. The skill tests whether the combination of d and e (and b being false) triggers the correct label, ensuring the promotion is applied when both the subtotal threshold and store-brand item are met.

## OD05-004

The correct promotion is "Double points" for all cases where the customer's first order (a) is true. The submitted label "No promotion" is incorrect because the first condition (a) triggers "Double points" regardless of other factors. This rule prioritizes first-time orders, aligning with the shared fact across all three cases.

**Skill:** If the customer's first order (a is true), apply "Double points". Otherwise, evaluate subsequent conditions.\
**Testable Condition:** When `a` (prior completed orders = 0) is true, the promotion is "Double points", overriding other conditions.

## OD05-005

The promotion "CNY 20 off" is applied when the merchandise subtotal before discounts and excluding shipping is at least CNY 200. This is determined by evaluating the condition **d** (merchandise subtotal ≥ CNY 200) as the first true condition in the ordered set of three conditions for each instance. If **d** is true, the promotion is triggered regardless of other conditions, as all three observations with correct labels include **d** as a true condition. The default ("No promotion") applies only if **d** is false.

**Testable Condition:**\
If the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (**d**), then the promotion "CNY 20 off" is applied.\
**Rejection:** If **d** is false, the label "CNY 20 off" is excluded.

## OD05-006

The skill is: If the customer is a first-time order (a), a member (b), or placed the order through the app (c), then the promotion applied is "Double points".

**Testable Condition:**\
If (a OR b OR c) is true, then the promotion is "Double points". This rule aligns with all provided observations where "Double points" was correct, as each case met at least one of these conditions. The rejection of other promotions (e.g., "CNY 20 off" or "Free shipping") is implied by the absence of conditions like d (subtotal ≥ CNY 200) or e (store-brand item) being prioritized over a/b/c.

## OD05-007

The skill is: If the order was placed on a weekend (f) and the merchandise subtotal is at least CNY 200 (d), then apply "Free shipping". This condition aligns with the observation where "Free shipping" was correct for an order with a Saturday placement and a subtotal exceeding 200. The rule prioritizes weekend orders with sufficient subtotal, ensuring the promotion is triggered when both criteria are met.

## OD05-008

The skill is that if the order was not placed through the app (order_channel is not "app"), then the promotion applied is "No promotion". This is supported by both observations where the order was placed via Website (c is false), and the correct label was "No promotion". The presence of other conditions (like membership status or subtotal) does not override this default when the order channel is not the app.
