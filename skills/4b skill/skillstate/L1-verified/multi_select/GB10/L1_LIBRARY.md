# L1 Skill Library

## GB10-001

The gift box must include the birthday card (c), Tea (a), Cookies (b), and Coaster (y) in all cases. If the order is for a birthday occasion (birthday: true), add the Decorative ribbon (e). If the customer's first order (first_order: true), include the Brand sticker (x) and Extra cushioning pad (f). These decisions are based on observed patterns, but exceptions exist. For example, in profile-27, the box included 'd' (Tasting sample) and 'f' (Extra cushioning pad) despite birthday: true and first_order: false, contradicting the policy's claim of no exceptions. The policy must strictly adhere to the mandatory items and conditional additions without including unrequired items.

## GB10-002

The gift box must include the birthday card (c) when the order has a birthday occasion (birthday: true). If courier delivery is required (courier: true), add the tasting sample (d) and extra cushioning pad (f). Additionally, if the order is a first purchase (first_order: true), include the cookies (b). The box must contain exactly one unit of each required item and no others, sealed only after all required items are packed. The policy uses fixed rules based on order attributes, with no additional items unless explicitly required by the attributes. Rewards are earned only for the first pack of each required item, and sealing is allowed only when the box contains exactly the required items.

## GB10-003

The L1 skill determines required shelf items based on order attributes. 'Birthday card' (c) is required when 'Birthday occasion' is true. 'Decorative ribbon' (e) is required when 'Gift wrapping' is true, as evidenced by counterexamples where packing 'e' resulted in rewards. 'Tea' (a) and 'Coaster' (y) are standard required items. 'Cookies' (b) and 'Tasting sample' (d) are added conditionally, but incomplete packing (e.g., missing 'c') leads to task_success failure. The policy mandates exactly one unit of each required item; extra items or missing required items invalidate the seal. Rewards are given for the first pack of required items, not for optional ones. 'Decorative ribbon' (e) is required when 'Gift wrapping' is true, contradicting the original skill's assertion that it is not rewarded in such cases.

## GB10-004

The task requires packing exactly one unit of each required item based on order attributes. Required items are 'a' (Tea), 'b' (Cookies), and 'f' (Extra cushioning pad), which align with order attributes in most cases. The Brand sticker 'x' was added in R20 but lacks clear attribute linkage, suggesting it may be required regardless of member status. However, the policy's exact mapping of attributes to items remains ambiguous, as evidenced by inconsistent inclusion of 'c' (Birthday card) and 'y' (Coaster) in sealed boxes. The policy explicitly requires 'a', 'b', and 'f' but does not clearly define 'x' or other items based on attributes. Task failures occur when extra items are included, confirming 'a', 'b', and 'f' as required, while 'x' and others are ambiguous.

## GB10-005

The L1 skill for this bucket determines which shelf items are required based on the order's attributes. 'Brand sticker' (x) is not required by any attribute but is always included, leading to reward 0 for packing it in R07/step/3 and R20/step/2. 'Coaster' (y) is required only when 'courier' is false (R20), aligning with the policy. 'Birthday card' (c) and 'Extra cushioning pad' (f) are always required, while 'Tea' (a) and 'Cookies' (b) are required for 'first_order' true. The policy allows items to be required by up to two attributes, but 'x' violates this by being always included. The reward for R07/step/3 and R20/step/2 is corrected to 0, matching the expected outcome. The revised rule ensures items are packed only when explicitly required by attributes, not by default inclusion. The reward is 0 for these steps, as the item is not required by any attribute. The JSON reflects this correction, aligning with the observed outcomes and policy constraints. The final JSON is valid and concise, adhering to the token limit.

## GB10-006

The gift box must include 'a' (Tea) and 'y' (Coaster) as always required items. 'c' (Birthday card) is required when the order has a birthday. 'f' (Extra cushioning pad) is required when courier delivery is true. 'e' (Decorative ribbon) is required when gift_wrap is true. 'x' (Brand sticker) is required when the customer is a store member. Other items are not required based on the observed conditions.

## GB10-007

The L1 skill for packing the gift box is determined by the order's attributes. Items are packed based on the following rules: 'a' (Tea) and 'b' (Cookies) are always required. 'f' (Extra cushioning pad) is required when 'gift_wrap' is true. 'c' (Birthday card) is required when 'birthday' is true. 'x' (Brand sticker) is required when 'member' is true. 'y' (Coaster) is required when 'courier' is true. 'd' (Tasting sample) and 'e' (Decorative ribbon) are included when 'birthday' is true. Items are packed according to these conditions, ensuring the box contains exactly one unit of each required item before sealing. (Corrected rule: 'a' and 'b' are always required, not conditional on 'gift_wrap'.)

## GB10-008

The item 'b' (Cookies) is packed when 'gift_wrap' is true or 'birthday' is true, supported by 13/20 cases. However, 10 cases with 'gift_wrap' false also included 'b' when 'birthday' was true, indicating exceptions. The policy requires 'gift_wrap' as a key attribute but allows exceptions based on 'birthday'. The reward prediction should be 1 when 'gift_wrap' is true or 'birthday' is true, and 0 otherwise. Previous errors failed to account for 'birthday' in predictions. The correct rule aligns with the policy and observed data, ensuring consistency with 10 consistent cases and 10 contradicted cases where 'gift_wrap' was false but 'birthday' was true. The reward is 1 for 'gift_wrap' true or 'birthday' true, 0 otherwise.

## GB10-009

The gift box must include the Birthday card (c) as the 'birthday' attribute is always true across all orders. When 'gift_wrap' is marked true, add Tea (a), Cookies (b), and Extra cushioning pad (f) to the box. These items are consistently packed in all cases where gift wrapping is required, aligning with the policy that items are required based on up to two attributes. Other items (d, e, x, y) are not required based on the observed data, as they are not consistently included in the final sealed boxes.

## GB10-010

The Tasting sample (d) is always packed regardless of order attributes, as evidenced by its consistent inclusion in all cases with a reward of 1. This item is required in every scenario, indicating it is always needed for the task, irrespective of birthday, member status, first_order, gift_wrap, or courier attributes.

## GB10-011

The 'e' item (Decorative ribbon) is required when 'gift_wrap' is true, as evidenced by its consistent inclusion in all four cases where gift_wrap was marked Yes. This aligns with the policy that items are packed based on order attributes, and 'e' is always added when gift_wrap is true, regardless of other attributes like birthday or courier. The item's inclusion in all such cases (R13, R14, R17, R18) confirms its dependency on the 'gift_wrap' attribute, with no exceptions observed in the provided records.

## GB10-012

The 'Extra cushioning pad' (item 'f') is always required for packing, as it is consistently added in all recorded cases regardless of order attributes. Other items are included based on the order's attributes: 'Birthday card' (c) is required when 'Birthday occasion' is marked Yes, 'Cookies' (b) and 'Tea' (a) are included in cases with 'first_order' or 'gift_wrap' set to true, and 'Decorative ribbon' (e) is added when 'gift_wrap' is true. 'Brand sticker' (x) and 'Coaster' (y) are occasionally included in cases with 'member' status or 'courier' delivery, but these are not consistently mandated. The policy prioritizes 'f' as a fixed requirement, while other items depend on specific order characteristics.
