# L1 Skill Library

## GB02-001

The task requires packing exactly one unit of each required item based on order attributes. The 'Birthday card' (c) is always included, regardless of attributes. 'Cookies' (b) and 'Tea' (a) are consistently required in all cases. 'Extra cushioning pad' (f) is included when courier delivery is true. 'Tasting sample' (d) is added when birthday is false. 'Brand sticker' (x) and 'Coaster' (y) are included based on member status and courier delivery, but these are not consistently required. The policy mandates that all required items are packed once, and sealing occurs only when the box contains exactly the required items.

## GB02-002

The gift box must include Tea (a) and Cookies (b) always. Tasting sample (d) is always included. Birthday card (c) is added when the order has a birthday (birthday: true). Decorative ribbon (e) is added when the order has a birthday. Brand sticker (x) and Coaster (y) are added when the customer is a member (member: true) and gift wrapping is false (gift_wrap: false). All items are packed based on these conditions, with no exceptions. The final box must contain exactly one unit of each required item and no others, sealed only when all conditions are met.

## GB02-003

The gift box must include the decorative ribbon (e) when gift_wrap is true, tea (a) and cookies (b) as standard items, and the extra cushioning pad (f) only when courier is true. The birthday card (c) is not required. The policy is fixed, and items are packed based on order attributes, not other factors like membership or birthday. Packing f when courier is false violates the policy, despite some counterexamples where it was rewarded. The fixed policy dictates exact item inclusion, with no exceptions.

## GB02-004

The 'Brand sticker' (item x) is always packed, as it appears in all cases regardless of order attributes. Other items are packed based on specific conditions: 'Cookies' (b) and 'Tea' (a) are included in cases with 'gift_wrap' true or 'member' true, while 'Birthday card' (c) and 'Tasting sample' (d) are added when 'birthday' is true. 'Decorative ribbon' (e) and 'Coaster' (y) are included in cases with 'gift_wrap' true or 'member' true. However, 'Extra cushioning pad' (f) is only packed in cases where 'courier' is true. The policy mandates that 'x' is always required, while other items depend on up to two attributes, as evidenced by the consistent inclusion of 'x' across all scenarios.

## GB02-005

The item 'y' (Coaster) is not universally required, as historical evidence contradicts the claim. In three recorded cases, 'y' was packed despite varying order attributes, but the expected reward was 0, indicating the system does not consider it required. The policy likely does not mandate 'y' across all scenarios, and the skill's assertion of universal requirement is invalid. The reward should be 0 for these instances, as the system rejects the prediction of 1. The rule must be revised to reflect that 'y' is not always required, aligning with historical outcomes where it was packed but not rewarded. The correct reward is 0, as the system's prior prediction was incorrect in all three cases.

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

The L1 skill for packing the gift box mandates unconditionally including 'Extra cushioning pad' (f) due to its consistent inclusion in all 12 successful cases, each earning a reward of 1. Other items are conditionally added based on order attributes: 'Birthday card' (c) when 'birthday' is true, 'Brand sticker' (x) when 'member' is true, and 'Gift wrapping' (gift_wrap) when 'courier' is true. The policy requires exactly one unit of each required item, with 'f' always present, and sealing is only permitted when the box meets this exact composition. The cross-feedback case with a zero reward for packing 'f' is uncertain due to ambiguous state conditions, but the explicit rule on 'f' remains valid.
