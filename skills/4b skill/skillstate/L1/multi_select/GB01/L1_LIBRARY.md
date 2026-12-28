# L1 Skill Library

## GB01-001

The L1 skill for this bucket involves packing 'b' (Cookies) and 'f' (Extra cushioning pad) when the order has courier delivery (true) and no other attributes (birthday, member, first_order, gift_wrap) marked as true. These items are required based on courier delivery, while other items like 'd' (Tasting sample) and 'a' (Tea) are not required, as evidenced by the 0 reward for packing 'd' and the failed task_success in the case_outcomes. The box must be sealed only when exactly these two items are present, with no additional items, to meet the task criteria.

## GB01-002

The task requires packing exactly one unit of each required shelf item based on the order's attributes. For the given case, the customer is a store member (member: true), not a birthday occasion (birthday: false), and no gift wrap (gift_wrap: false). The required items include 'a' (Tea), 'b' (Cookies), 'f' (Extra cushioning pad), 'x' (Brand sticker), 'y' (Coaster), and 'e' (Decorative ribbon). Packing 'e' (Decorative ribbon) was part of the process, but the final sealed box contained all these items, resulting in task_success: false. The policy mandates that the box must contain exactly one of each required item, and the example shows that the correct packing included 'a', 'f', 'y', 'b', 'x', and 'e', though the sealing step failed to meet the criteria, indicating a need to ensure all required items are present in the final sealed box.

## GB01-003

The L1 skill for this bucket involves determining which shelf items to pack based on the order's attributes. When the order has a birthday (birthday: true), the birthday card (c) is required. If the customer is a member (member: true), the brand sticker (x) is required. Other items are packed only if they align with the order's attributes, such as gift_wrap or courier delivery, which are false in all cases. The correct box must contain exactly one unit of each required item, with no extras. The policy dictates that the final sealed box must match the required items based on these conditions, and any deviation results in task_success being false.

## GB01-004

The 'Brand sticker' (item x) is always packed in the gift box, regardless of order attributes. In all four observed cases, x was added to the box, regardless of whether the customer is a member, the occasion is birthday, or delivery method. This suggests that the 'Brand sticker' is a required item in every scenario, based on the consistent inclusion in all recorded attempts. The policy allows items to be required according to up to two attributes, but the data shows x is packed universally, indicating it is always required.

## GB01-005

The L1 skill determines that the required items for packing are 'a' (Tea), 'f' (Extra cushioning pad), and 'x' (Brand sticker), based on the member status (true) and the absence of birthday, gift_wrap, and courier attributes. The pack action is applied to these items, and the seal is called only after all required items are included exactly once. The example shows that adding 'y' (Coaster) resulted in a reward of 0, indicating it is not required. The correct packing sequence ensures the box contains exactly the required items without extra copies, as validated by the task's fixed policy.

## GB01-006

The item 'a' (Tea) is consistently required in all cases, as evidenced by its inclusion in every successful pack action across 20 members. The packing policy mandates that 'a' is always added to the box, with a reward of 1 for its first pack. Other items are packed based on order attributes: 'c' (Birthday card) is required when 'birthday' is true, 'f' (Extra cushioning pad) is required when 'gift_wrap' is true, and 'x' (Brand sticker) is added in cases where 'member' is true. The sealing process is successful only when the box contains exactly one unit of each required item, with 'a' always present as a mandatory component.

## GB01-007

The 'Cookies' (item b) is always packed into the gift box regardless of the order's attributes, as evidenced by the historical records where 'b' was consistently included in all cases. This pattern holds across varying values of birthday, member, first_order, gift_wrap, and courier. Other items are not required based on the given attributes, as they were not consistently packed in the observed cases.

## GB01-008

The Birthday card (item c) is always packed when the order's 'birthday' attribute is true, as evidenced by 11 cases where it was added in the first step and rewarded. Other items are packed based on varying attributes like gift_wrap and courier, but the consistent requirement is the Birthday card for all orders with a birthday occasion. The policy mandates that 'c' is always included when 'birthday' is true, while other items are conditionally packed according to their attributes.

## GB01-009

The 'd' item (Tasting sample) is consistently packed in all cases where the 'pack' action was executed, regardless of order attributes. Other items are determined by the order's attributes: 'c' (Birthday card) is included when 'birthday' is true, 'e' (Decorative ribbon) is added when 'courier' is true, and 'x' (Brand sticker) and 'f' (Extra cushioning pad) are packed based on membership and first-order status. The 'd' item is always included, while 'a' (Tea) and 'b' (Cookies) are added when 'gift_wrap' is true or 'member' is true. The final box must contain exactly one unit of each required item, with 'd' being a guaranteed component due to its consistent inclusion across all observed cases.

## GB01-010

Pack the 'Decorative ribbon' (e) as it is required when 'gift_wrap' is true, which is always the case. This item is consistently added in all scenarios where 'gift_wrap' is active, and since 'gift_wrap' is always true across all orders, 'e' must be included in the box. The policy mandates that each shelf item is evaluated based on up to two attributes, and 'gift_wrap' alone determines the inclusion of 'e' in every valid packing scenario.

## GB01-011

The task requires packing 'f' (Extra cushioning pad) when 'gift_wrap' is true or 'member' is true, 'c' (Birthday card) when 'birthday' is true, and 'x' (Brand sticker) when 'member' is true. 'f' is consistently added in 5/11 cases where 'gift_wrap' is true and 4/11 where 'member' is true. 'c' is added in 5/11 cases where 'birthday' is true. 'x' is added in 2/11 cases where 'member' is true. Other items like 'a' (Tea) and 'b' (Cookies) are not consistently required and are only added in specific cases, not based on the defined attributes. The policy mandates that each item is evaluated independently based on the order's attributes, and 'f', 'c', and 'x' are the only items consistently required across the observed cases.
