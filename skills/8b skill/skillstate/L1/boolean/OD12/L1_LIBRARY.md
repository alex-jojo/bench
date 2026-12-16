# L1 Skill Library

## OD12-001

The correct promotion is "Free shipping" when the merchandise subtotal is at least CNY 200 (d) and the order is not on a weekend (f is false), and "Double points" when the order includes a store-brand item (e) and is placed on Saturday (f). The submitted label "CNY 20 off" is incorrect in both cases, indicating the promotion depends on these conditions rather than the customer's membership or order channel.

## OD12-002

The reusable skill is: **If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d), apply "CNY 20 off". Otherwise, apply "No promotion".**\

This rule aligns with the observations where the submitted label "Free shipping" was incorrect. In cases where both **e** (store-brand item) and **d** (subtotal ≥ CNY 200) are true, the correct promotion is "CNY 20 off" (e.g., second and third observations). When these conditions are unmet (e.g., first observation: e false, fourth observation: d false), the default "No promotion" applies. This explains why "Free shipping" was incorrect in all cases.

## OD12-003

The skill is determined by evaluating three conditions in sequence, with the first true condition dictating the promotion. The conditions are:\
1. **If the customer is a member (b) or it's their first order (a)** → "Double points".\
2. **Else if the order was placed through the app (c) or the subtotal is ≥ CNY 200 (d)** → "CNY 20 off".\
3. **Else if the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)** → "Free shipping".\
**Default**: "No promotion" if none of the above apply.\

The submitted label "No promotion" is incorrect when any of the three conditions (a/b, c/d, e/f) is true, as all observed cases triggered a valid promotion. The skill ensures promotions are applied based on priority: membership/status, order channel/subtotal, and store-brand/day.

## OD12-004

The promotion "CNY 20 off" is applied when the customer is a member and placed through the app (membership status is "Member" and order channel is "App") **or** the order is placed on Saturday. This rule captures all instances where the correct label was "CNY 20 off," as it satisfies either condition (c AND b) or f. The promotion does not depend on the subtotal, product brands, or prior orders.\

**Skill:**\
If (membership is "Member" AND order is placed through the app) OR the order is placed on Saturday, then apply "CNY 20 off."\
This rule is testable and aligns with all observed cases where the correct label was "CNY 20 off."

## OD12-005

The skill is: If the customer is a member (b) and placed the order via the app (c), then apply "Double points". This rule aligns with the example where both conditions are true, triggering the correct promotion. Other conditions (like subtotal or store-brand items) are secondary and do not override this combination. The rule is testable by checking if the membership status and app placement are both true, ensuring "Double points" is applied first.

## OD12-006

The skill is: If the order was placed via the app (c) or the merchandise subtotal is at least CNY 200 (d), then "Free shipping" is applied. This rule aligns with the observation where the customer used the app (c) and met the subtotal threshold (d), triggering the promotion. The conditions ensure that "Free shipping" is prioritized over other promotions when either c or d is true, while the default ("No promotion") applies if neither condition is met.

## OD12-007

The reusable skill is: If the order is not a first order (a is false), not a member (b is false), not placed through the app (c is false), the subtotal is less than CNY 200 (d is false), does not include a store-brand item (e is false), and was not placed on a weekend (f is false), then the promotion is "No promotion". This rule leverages the absence of all qualifying conditions to default to no promotion, ensuring consistency when none of the specific promotion criteria are met.
