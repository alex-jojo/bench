# L1 Skill Library

## GB12-001

The gift box must include Tea (a), Cookies (b), and Decorative ribbon (e) as required items. Additional items are added based on order attributes: if the order is for a birthday, include the Birthday card (c); if courier delivery is selected, add Extra cushioning pad (f); and if it's a first order, include Tasting sample (d). These decisions align with the fixed packing policy, ensuring all required items are packed according to the order's specific attributes.

## GB12-002

The L1 skill for packing and sealing the gift box involves determining which shelf items to include based on the order's attributes. For a first_order with no member status, the fixed policy requires items like 'a' (Tea), 'b' (Cookies), 'd' (Tasting sample), and 'x' (Brand sticker) to be packed. These items are selected because they align with the first_order attribute and the absence of other attributes (birthday: false, gift_wrap: false, courier: false). The box must be sealed only when it contains exactly these items in one unit each, as seen in the example where packing 'x' (Brand sticker) added to the box but sealing resulted in a task_success of false. The policy ensures that each item is packed according to the fixed rules, and sealing is confirmed only when the box meets the required configuration.

## GB12-003

The 'y' (Coaster) is consistently packed in all cases, indicating it is always required. Other items are packed based on order attributes: 'a' (Tea) is present in two cases, 'b' (Cookies) in one, 'd' (Tasting sample) in one, 'f' (Extra cushioning pad) in one, and 'e' (Decorative ribbon) in one. However, the final sealed boxes in case_outcomes failed to meet the task criteria, suggesting that additional items or conditions may be required for a successful seal. The policy requires exactly one unit of every required item, but the observed outcomes show variability in packed items across different order attributes, with 'y' being the only item consistently included.

## GB12-004

The 'a' item (Tea) is always packed in every case, as it is included in all action steps with a reward of 1. This indicates that 'a' is a required item regardless of order attributes, as it is consistently added to the box before sealing. The final sealed box must contain exactly one unit of 'a' and other required items, but the historical data shows 'a' is always included in the packing process, suggesting it is a mandatory item under the store's policy.

## GB12-005

The 'Cookies' item (b) is always required in the packing process, as evidenced by its consistent inclusion in all historical cases where it was explicitly packed. Other items are determined by the order attributes: 'Birthday card' (c) is required when the order is for a birthday, 'Tasting sample' (d) is required for courier delivery, 'Decorative ribbon' (e) is required for birthday occasions, 'Extra cushioning pad' (f) is required for first orders, and 'Brand sticker' (x) is required for member orders. The 'Coaster' (y) is always included regardless of attributes. The fixed packing policy ensures that 'b' is always added, while other items are conditionally included based on the order's specific attributes.

## GB12-006

The Birthday card (item c) is always packed when the 'birthday' attribute is true, as evidenced by five cases where this condition was met. In all instances, packing 'c' resulted in a reward of 1, confirming its necessity for birthday occasions. Other items (e.g., 'a', 'b', 'e', 'f') are packed based on additional attributes like 'gift_wrap' or 'courier', but the Birthday card is explicitly required when 'birthday' is true. This pattern holds across all five cases, with no exceptions noted in the historical records.

## GB12-007

The 'Tasting sample' (item d) is always packed in all cases, as evidenced by its consistent inclusion in the box across 14 member records. However, the task's success depends on the final sealed box containing exactly the required items, which are determined by the order attributes. While 'gift_wrap' is true in some cases, 'd' is packed regardless of this attribute. The presence of 'd' in the box is always rewarded, but the task's success is determined by the final sealed box matching the required items, not just the inclusion of 'd'.

## GB12-008

The 'Decorative ribbon' (item e) is always packed because it is a required item when gift wrapping is enabled, which is always true. This is evidenced by the reward of 1 for packing 'e' in all cases, indicating it is a necessary component for the gift box. The policy mandates including 'e' due to the fixed packing rules, as confirmed by the consistent inclusion in successful packing attempts across different order attributes.

## GB12-009

The 'Extra cushioning pad' (item 'f') is always required for courier delivery, as indicated by the consistent packing in all cases where courier is true. This aligns with the policy that items are packed based on up to two attributes, and 'f' is universally included due to the fixed 'courier' attribute being true across all orders. Other items may vary based on attributes like 'birthday' or 'member', but 'f' is a mandatory addition for all courier orders.
