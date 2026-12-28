# L1 Skill Library

## GB02-001

The task requires packing exactly one unit of each required item based on order attributes. The 'Birthday card' (c) is always included, regardless of attributes. 'Cookies' (b) and 'Tea' (a) are consistently required in all cases. 'Extra cushioning pad' (f) is included when courier delivery is true. 'Tasting sample' (d) is added when birthday is false. 'Brand sticker' (x) and 'Coaster' (y) are included based on member status and courier delivery, but these are not consistently required. The policy mandates that all required items are packed once, and sealing occurs only when the box contains exactly the required items.

## GB02-002

The gift box must include Tea (a) and Cookies (b) always. Tasting sample (d) is always included. Birthday card (c) is added when the order has a birthday (birthday: true). Decorative ribbon (e) is added when the order has a birthday. Brand sticker (x) and Coaster (y) are added when the customer is a member (member: true) and gift wrapping is false (gift_wrap: false). All items are packed based on these conditions, with no exceptions. The final box must contain exactly one unit of each required item and no others, sealed only when all conditions are met.

## GB02-003

The gift box must include the decorative ribbon (e) when gift_wrap is true, the extra cushioning pad (f) when courier is false, and tea (a) and cookies (b) as standard items. The birthday card (c) is not required in this case, as the task success was false despite including these items, indicating that the required items are determined by the fixed policy rather than the birthday attribute. The packing policy requires exactly one unit of each item based on the order's attributes, with no additional items beyond the specified requirements.

## GB02-004

The 'Brand sticker' (item x) is always packed, as it appears in all cases regardless of order attributes. Other items are packed based on specific conditions: 'Cookies' (b) and 'Tea' (a) are included in cases with 'gift_wrap' true or 'member' true, while 'Birthday card' (c) and 'Tasting sample' (d) are added when 'birthday' is true. 'Decorative ribbon' (e) and 'Coaster' (y) are included in cases with 'gift_wrap' true or 'member' true. However, 'Extra cushioning pad' (f) is only packed in cases where 'courier' is true. The policy mandates that 'x' is always required, while other items depend on up to two attributes, as evidenced by the consistent inclusion of 'x' across all scenarios.

## GB02-005

The item 'y' (Coaster) is always required in the packing process, regardless of the order's attributes. In all recorded cases, 'y' was packed into the box, even when the order's attributes (such as birthday, member status, first_order, gift_wrap, or courier) varied. This suggests that 'y' is universally required, possibly linked to a policy not explicitly defined by the provided fact definitions. However, based on the historical evidence, 'y' is consistently included in the packed items across all scenarios, indicating it is always required.

## GB02-006

The 'a' item (Tea) is always packed in the gift box, as evidenced by its consistent inclusion in all 20 cases with a reward of 1 for each first pack. This pattern holds across varying order attributes (birthday, member, first_order, gift_wrap, courier), with 'a' being required in every step. The policy dictates that 'a' is always required, as it appears in every case's final box before sealing, confirming its universal necessity regardless of order specifics.

## GB02-007

The box must always include 'b' (Cookies) as a required item, and other items are determined by the order attributes. 'b' is packed in every step where the action was taken, indicating it is always required. Additional items are added based on the order's birthday, member status, first_order, gift_wrap, and courier attributes, but the box must contain exactly one unit of each required item and no others. 'b' is consistently packed first in all cases, and its inclusion is mandatory regardless of other factors.

## GB02-008

The birthday card (item c) is always required when the 'Birthday occasion' is marked true, as evidenced by all five cases where birthday was true and the card was packed. Other items are packed based on order attributes, but the card is a fixed requirement for birthday orders. The policy requires exactly one unit of each required item, with the birthday card consistently included in successful seals when applicable.

## GB02-009

The 'd' item (Tasting sample) is always required for packing, regardless of order attributes, as evidenced by its consistent inclusion in all successful cases where it was packed and rewarded. This pattern holds across all four cases, with 'd' being added to the box in every instance, even when 'gift_wrap' was false (e.g., case R13). The reward of 1 for packing 'd' in each case confirms its necessity, indicating that it is always required under the store's packing policy.

## GB02-010

The item 'e' (Decorative ribbon) is packed when the order's 'birthday' attribute is true. This is evidenced by 7 out of 11 cases where 'birthday' was true, and 'e' was added with a reward of 1. In cases where 'birthday' was false, 'e' was not packed. The inclusion of 'e' is consistently tied to the 'birthday' condition across all recorded episodes, with no correlation to other attributes like 'member', 'first_order', 'gift_wrap', or 'courier'.

## GB02-011

The L1 skill for packing the gift box requires always including the 'Extra cushioning pad' (item f) due to its consistent inclusion in all successful cases, as evidenced by the reward of 1 for packing it in every scenario. Other items are determined by the order's attributes: birthday (true) necessitates a birthday card (c), member status (true) may require a brand sticker (x), and courier delivery (true) ensures gift wrapping (gift_wrap). The policy mandates packing 'f' unconditionally, while other items are added based on specific order characteristics. The final box must contain exactly one unit of each required item, with 'f' always present, and sealing is only allowed when the box meets this exact composition.
