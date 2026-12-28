# L1 Skill Library

## GB04-001

The 'c' item (Birthday card) is always required, as it was packed in all three cases regardless of order attributes. Other items are packed based on the order's attributes, but the policy indicates that each candidate may be required according to up to two attributes. The 'c' item's inclusion in all cases suggests it is universally required, while other items' inclusion depends on specific order conditions like birthday, member status, or courier delivery, though this is not explicitly confirmed by the data.

## GB04-002

The Tasting sample (item d) is always packed in the gift box, as evidenced by its inclusion in all 7 historical cases. It was added in every scenario where the task was executed, regardless of order attributes like birthday, member status, or courier delivery. The feedback for packing d was consistently 0, indicating it is an unneeded item but still required by the fixed packing policy. The item is always included in the box, even when other attributes vary, suggesting it is a mandatory component of the packing process.

## GB04-003

The gift box must include 'e' (Decorative ribbon) always, 'c' (Birthday card) when the order has a birthday occasion, and 'f' (Extra cushioning pad) when courier delivery is selected. 'b' (Cookies) and 'a' (Tea) are consistently required in all cases, while 'd' (Tasting sample) and 'y' (Coaster) are conditionally included based on the order's attributes. 'x' (Brand sticker) and 'd' (Tasting sample) are not required in any observed cases. The packing policy ensures that each required item is included once, and the box is sealed only when all required items are present in exact quantities, with 'e' always being part of the final sealed box.

## GB04-004

The task requires packing and sealing a gift box based on order attributes. Items are included according to the order's 'birthday' (include 'c' if true), 'member' (include 'x' if true), 'first_order' (include 'y' if true), 'courier' (include 'f' if true), and default items 'b' (Cookies) and 'a' (Tea) are always included. The box must contain exactly one unit of each required item, with 'f' (Extra cushioning) and 'y' (Coaster) consistently included across all cases. The sealing process confirms the box contains all required items without extras, with 'c' (Birthday card) sometimes included even when 'birthday' is false, suggesting it may be a default or secondary condition.

## GB04-005

The Brand sticker (x) is always packed. The birthday card (c) is packed when the order has a birthday occasion. The Tasting sample (d) and Coaster (y) are packed when courier delivery is selected. The Decorative ribbon (e) and Extra cushioning pad (f) are packed when gift wrapping is requested. The Tea (a) and Cookies (b) are always included in the box.

## GB04-006

The L1 skill for this bucket involves packing the Coaster (y) in all cases, as it is consistently added across all member records. The Birthday card (c) is required when the order is for a birthday (true), and the Brand sticker (x) is included when the customer is a member (true). Other items like Tea (a), Cookies (b), Extra cushioning (f), and Tasting sample (d) are added based on the order's attributes, but the exact requirements are not consistently tied to specific attributes. The Coaster (y) is always required, and the sealed box must contain exactly one unit of each required item, with no extra items. The policy dictates that items are packed according to at most two attributes, but the data shows that 'y' is added in all cases, suggesting it is universally required regardless of attributes.

## GB04-007

The L1 skill for the bucket is to always pack item 'a' (Tea) and include other items based on the order's attributes. 'a' is consistently added in all cases, indicating it is always required. Additional items like 'b' (Cookies), 'c' (Birthday card), 'f' (Extra cushioning), and 'y' (Coaster) are packed based on the order's birthday, member status, first_order, gift_wrap, and courier attributes. The policy requires that the box contains exactly one unit of every required item, with 'a' always included regardless of other factors. Other items are determined by the order's specific conditions, such as including 'c' for birthday occasions or 'f' for gift_wrap or courier delivery. The final seal is only completed when the box contains all required items without extras.

## GB04-008

The 'pack(b)' action (Cookies) is always required in all 20 cases, as it was executed in every scenario and rewarded 1 point each time. Despite varying order attributes (birthday, member, first_order, gift_wrap, courier), the fixed packing policy consistently includes 'b' in the box. However, the final sealed box may vary depending on other required items, as some cases included 'b' in the final box while others did not due to incomplete packing. The policy ensures 'b' is added when the action is taken, but task_success depends on exact item counts and no extra items.

## GB04-009

Pack the 'Birthday card' (item c) when the birthday occasion is true. This is required in all cases where the birthday attribute is marked true, as evidenced by the consistent reward of 1 for packing 'c' in scenarios with birthday = true. The 'Birthday card' is always added in such cases, aligning with the policy that items are required based on up to two attributes (birthday and gift_wrap, both true in all members). Other items like 'Cookies' (b) or 'Extra cushioning pad' (f) may be included based on additional attributes, but 'c' is a guaranteed required item when birthday is true.

## GB04-010

The 'Tasting sample' (d) is always packed, as it is included in all successful cases regardless of order attributes. Other items are packed based on the order's attributes: 'Birthday card' (c) is required when 'birthday' is true, 'Tea' (a) and 'Cookies' (b) are consistently included in all successful cases, and 'Decorative ribbon' (e) is added in cases where 'courier' is false. 'Extra cushioning pad' (f) is packed when 'gift_wrap' is true, and 'Brand sticker' (x) is included in some cases but leads to task failure. The policy dictates that 'd' is always required, while other items depend on specific order attributes, with 'a' and 'b' being universally present in successful outcomes.

## GB04-011

The 'Decorative ribbon' (e) is always required because 'gift_wrap' is true in all cases. The 'Birthday card' (c) is required when 'birthday' is true. Other items like 'Tea' (a), 'Cookies' (b), and 'Tasting sample' (d) are included in some cases but not consistently tied to specific attributes, suggesting they may be optional or based on other unobserved factors. The packing policy ensures 'e' is always added, and 'c' is added when 'birthday' is true, while other items are packed based on context-specific conditions not fully defined in the evidence.

## GB04-012

The L1 skill for the bucket involves packing the 'Extra cushioning pad' (item 'f') when 'gift_wrap' is marked true, which is consistently true across all cases. This item is always added to the box, as evidenced by its inclusion in every successful pack step (e.g., cases R04, R05, R06, R09, R17, R20). The policy requires 'f' to be included when 'gift_wrap' is true, which is a fixed attribute in all scenarios. While other items like 'Cookies' (b), 'Birthday card' (c), and 'Tea' (a) are sometimes packed based on attributes like 'birthday' or 'member', 'f' is universally required due to the persistent 'gift_wrap' condition. The skill ensures 'f' is packed in all cases, aligning with the fixed packing policy.
