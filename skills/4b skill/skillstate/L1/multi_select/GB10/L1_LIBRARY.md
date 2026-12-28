# L1 Skill Library

## GB10-001

The gift box must include the birthday card (c), Tea (a), Cookies (b), and Coaster (y) in all cases. If the order is for a birthday occasion (birthday: true), add the Decorative ribbon (e). If the customer's first order (first_order: true), include the Brand sticker (x) and Extra cushioning pad (f). These decisions are based on observed patterns from two cases: R09 (birthday: true, first_order: false) included e, while R20 (birthday: false, first_order: true) included x and f. The policy ensures required items are packed according to order attributes, with no exceptions to the mandatory items.

## GB10-002

The gift box must include the birthday card (c) when the order has a birthday occasion (birthday: true). If courier delivery is required (courier: true), add the tasting sample (d) and extra cushioning pad (f). Additionally, if the order is a first purchase (first_order: true), include the cookies (b). The box must contain exactly one unit of each required item and no others, sealed only after all required items are packed. The policy uses fixed rules based on order attributes, with no additional items unless explicitly required by the attributes. Rewards are earned only for the first pack of each required item, and sealing is allowed only when the box contains exactly the required items.

## GB10-003

The L1 skill for this bucket involves determining which shelf items to pack based on the order's attributes. When 'Birthday occasion' is true (birthday: true), the 'Birthday card' (c) is required. The 'Decorative ribbon' (e) is packed in this case but not rewarded, suggesting it may not be required. The 'Tea' (a) and 'Coaster' (y) are included in the box, likely as standard items. The 'Tasting sample' (d) and 'Cookies' (b) are added in a later step, but the task_success is false, indicating incomplete fulfillment. The policy requires packing exactly one unit of each required item, with 'seal()' called only when the box contains all required items without extras. The packing order is unrestricted, but the final box must match the required items based on the order's attributes.

## GB10-004

The task requires packing exactly one unit of each required item based on the order attributes. In both cases, 'a' (Tea), 'b' (Cookies), and 'f' (Extra cushioning pad) were packed, but the task failed due to incomplete requirements. The brand sticker 'x' was added in R20, suggesting it may be required regardless of member status. However, the sealing process in both cases included extra items (e.g., 'd' in R15, 'c' and 'y' in R20), leading to task_success of false. The required items are likely 'a', 'b', 'f', and possibly 'x', but the policy's exact mapping to attributes remains unclear from the observed outcomes.

## GB10-005

The L1 skill for this bucket determines which shelf items are required based on the order's attributes. The 'Birthday card' (c) is included in both cases, even when the 'birthday' attribute is false, suggesting it is always required. The 'Brand sticker' (x) is included when 'gift_wrap' is true (R07) and also in R20, indicating it may be required regardless of gift wrap. 'Extra cushioning pad' (f) is included in both cases, possibly due to courier delivery (true in R07, false in R20), but its inclusion is not strictly tied to any single attribute. 'Tea' (a) and 'Cookies' (b) are included in both cases, likely due to 'first_order' being true in both. 'Coaster' (y) is included in R20 when 'courier' is false, suggesting it may be required under different conditions. The policy requires that each item is required according to at most two attributes, but the observed cases show that some items are included regardless of specific attributes, aligning with the recorded outcomes.

## GB10-006

The gift box must include 'a' (Tea) and 'y' (Coaster) as always required items. 'c' (Birthday card) is required when the order has a birthday. 'f' (Extra cushioning pad) is required when courier delivery is true. 'e' (Decorative ribbon) is required when gift_wrap is true. 'x' (Brand sticker) is required when the customer is a store member. Other items are not required based on the observed conditions.

## GB10-007

The L1 skill for packing the gift box is determined by the order's attributes. Items are packed based on the following rules: 'a' (Tea) and 'b' (Cookies) are always required when 'gift_wrap' is true. 'f' (Extra cushioning pad) is required when 'gift_wrap' is true. 'c' (Birthday card) is required when 'birthday' is true. 'x' (Brand sticker) is required when 'member' is true. 'y' (Coaster) is required when 'courier' is true. 'd' (Tasting sample) and 'e' (Decorative ribbon) are included when 'birthday' is true. Items are packed according to these conditions, ensuring the box contains exactly one unit of each required item before sealing.

## GB10-008

The item 'b' (Cookies) is packed when the order has 'gift_wrap' marked true. This is supported by 13 out of 20 cases where 'gift_wrap' was true, and 'b' was packed. While some cases with 'gift_wrap' false also included 'b', the majority of successful packings occurred when 'gift_wrap' was true, aligning with the policy that 'gift_wrap' is a key attribute for including 'b' in the box. Other attributes like 'birthday' or 'member' did not consistently determine the inclusion of 'b' across cases.

## GB10-009

The gift box must include the Birthday card (c) as the 'birthday' attribute is always true across all orders. When 'gift_wrap' is marked true, add Tea (a), Cookies (b), and Extra cushioning pad (f) to the box. These items are consistently packed in all cases where gift wrapping is required, aligning with the policy that items are required based on up to two attributes. Other items (d, e, x, y) are not required based on the observed data, as they are not consistently included in the final sealed boxes.

## GB10-010

The Tasting sample (d) is always packed regardless of order attributes, as evidenced by its consistent inclusion in all cases with a reward of 1. This item is required in every scenario, indicating it is always needed for the task, irrespective of birthday, member status, first_order, gift_wrap, or courier attributes.

## GB10-011

The 'e' item (Decorative ribbon) is required when 'gift_wrap' is true, as evidenced by its consistent inclusion in all four cases where gift_wrap was marked Yes. This aligns with the policy that items are packed based on order attributes, and 'e' is always added when gift_wrap is true, regardless of other attributes like birthday or courier. The item's inclusion in all such cases (R13, R14, R17, R18) confirms its dependency on the 'gift_wrap' attribute, with no exceptions observed in the provided records.

## GB10-012

The 'Extra cushioning pad' (item 'f') is always required for packing, as it is consistently added in all recorded cases regardless of order attributes. Other items are included based on the order's attributes: 'Birthday card' (c) is required when 'Birthday occasion' is marked Yes, 'Cookies' (b) and 'Tea' (a) are included in cases with 'first_order' or 'gift_wrap' set to true, and 'Decorative ribbon' (e) is added when 'gift_wrap' is true. 'Brand sticker' (x) and 'Coaster' (y) are occasionally included in cases with 'member' status or 'courier' delivery, but these are not consistently mandated. The policy prioritizes 'f' as a fixed requirement, while other items depend on specific order characteristics.
