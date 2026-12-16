# L1 Skill Library

## OD02-001

The promotion "CNY 20 off" is applied when **the order includes a store-brand item (e)** and **the order is placed on Saturday (f)**, **but only if the customer is a member (b)**. This rule is rejected by the second observation, where e and f are true but the correct label is false, indicating that membership status (b) is a necessary condition. The skill is:\
**If the order includes a store-brand item (e), is placed on Saturday (f), and the customer is a member (b), then "CNY 20 off" is applied.**\
This rule is invalidated by the second observation, where e and f are true, b is false (membership is "Regular customer"), and the correct label is false. Thus, the promotion "CNY 20 off" requires **e AND f AND b** to be true.

## OD02-002

The reusable skill is: If the order does not meet any of the conditions (a AND b, c OR d, e AND f), then the promotion is "No promotion". This rule aligns with the observation where the submitted label "Double points" was incorrect, and the correct outcome would be "No promotion" since none of the three conditions (first order and membership, app or subtotal ≥200, store-brand item on weekend) were satisfied. The testable condition is that the absence of any of these three conditions triggers the default promotion.

## OD02-003

The skill is: "Free shipping" is only applicable when the order is placed on a Saturday or Sunday (fact f). If the order day is not a weekend, "Free shipping" is not the correct promotion. This explains why both observations, where the order was placed on Wednesday (f is false), resulted in "Free shipping" being incorrect. The rule excludes "Free shipping" unless the order occurs on a weekend.

## OD02-004

The promotion applied is determined by evaluating the following ordered conditions:\
1. **If the customer is a first-time order (a) or a member (b)**, apply **Double points**.\
2. **If the order was placed via app (c) or the subtotal is at least CNY 200 (d)**, apply **CNY 20 off**.\
3. **If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)**, apply **Free shipping**.\
**Default**: If none of the above conditions are met, apply **No promotion**.\

This rule prioritizes the first true condition in the sequence, ensuring promotions are applied based on the most specific or earliest-occurring criteria. The submitted label "No promotion" is incorrect in all cases because the correct promotion is triggered by one of the three conditions (a, d, or e).

## OD02-005

The reusable skill is that the promotion "CNY 20 off" is applied when the customer has no prior completed orders (a), is a member (b), and the merchandise subtotal is at least CNY 200 (d). This rule aligns with the observed cases where these three conditions are satisfied, leading to the correct promotion. The presence of store-brand items (e) or weekend orders (f) does not affect this outcome, as they are excluded from the conditions. The skill can be tested by verifying if the combination of a, b, and d triggers the promotion in new instances.

## OD02-006

The reusable skill is to apply "Double points" when any of the following conditions are met in order: (a) the customer has no prior orders **or** is a member, (b) the order was placed through the app **or** the subtotal is at least CNY 200, or (c) the order includes a store-brand item **or** was placed on a Saturday. If none of these conditions are satisfied, the default is "No promotion". This rule aligns with all correct observations where "Double points" was applied, prioritizing earlier conditions to ensure consistency.

## OD02-007

The skill is: **If the order was placed through the app (c) and on Saturday or Sunday (f), then the promotion is "Free shipping".**\
This condition aligns with both observed cases where "Free shipping" was correct. The app channel (c) and weekend day (f) are the shared factors, overriding other variables like membership status (b) or store-brand items (e). The rule is testable by checking if both c and f are true, which would trigger the "Free shipping" promotion.

## OD02-008

The skill is: **"No promotion" is applied if the order is not placed through the app (c is false), the subtotal is less than CNY 200 (d is false), and the order includes a store-brand item (e is true) or is placed on Saturday (f is true).**

This rule captures the scenario where the three conditions (which likely involve app usage, subtotal threshold, and store-brand item or weekend placement) are not met, triggering the default "No promotion." The example's input satisfies the default by having a false subtotal (d) and a true store-brand (e), while the app condition (c) is false. The combination of these facts ensures the promotion rule fails, defaulting to "No promotion."
