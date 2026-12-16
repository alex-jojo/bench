# L1 Skill Library

## GB07-001

The L1 skill for this bucket involves correctly selecting required items based on order attributes, with specific attention to the 'birthday' flag. In the case of GB07-001 (action_id: step/2), packing item 'c' (Birthday card) earned a reward of 0, indicating it was not required when 'birthday' was false. The final sealed box included unnecessary items like 'c', leading to task_success: false. The policy requires evaluating items against at most two attributes, and in this case, 'c' should only be included if 'birthday' is true. The Coaster ('y') was already present in the initial box, suggesting it may be a default or always-required item. This case highlights that incorrect inclusion of items (e.g., 'c') when their conditions are unmet results in failed task outcomes, even if other items are correctly packed.

## GB07-002

The Tasting sample (item 'd') is not a required item under any observed conditions, as evidenced by zero reward for packing it in all cases (R05, R08, R09, R10, R12, R19). Despite being added in every episode, its inclusion did not contribute to task success, indicating it is either an optional item or mistakenly included. The policy does not mandate 'd' based on any combination of the five attributes (birthday, member, first_order, gift_wrap, courier), as no consistent pattern links its presence to specific order attributes across the cases. The fixed packing policy appears to prioritize other items (e.g., 'a', 'b', 'f', 'e', 'y') based on attributes like gift_wrap or first_order, but 'd' remains an unneeded addition in all instances.

## GB07-003

The L1 skill involves packing the items 'a' (Tea), 'b' (Cookies), 'd' (Tasting sample), 'e' (Decorative ribbon), 'f' (Extra cushioning pad), and 'y' (Coaster) in all scenarios, as these items are consistently included in the final box across different order attributes. The items 'c' (Birthday card) and 'x' (Brand sticker) are never required. This pattern holds regardless of the values of birthday, member, first_order, gift_wrap, or courier, as evidenced by two cases (R12 and R19) with differing attributes but identical required items. The policy appears to prioritize fixed shelf items over order-specific conditions for packing.

## GB07-004

The L1 skill involves packing the 'Extra cushioning pad' (item f) in all three cases, but this action did not earn a reward (reward: 0) in any instance. Despite this, the final sealed boxes contained additional items beyond what was required, leading to task failure (task_success: false). The pattern shows that packing item f was consistently attempted, but it was not a required item under the fixed policy, as evidenced by the absence of reward and the inclusion of extraneous items in the final box. The policy likely requires other items (e.g., 'a', 'b', 'c', 'd', 'y') based on attributes like first_order or member status, but the observed actions did not align with the correct item selection, resulting in incorrect final boxes.

## GB07-005

The L1 skill for this bucket involves selecting items based on the 'gift_wrap' and 'birthday' attributes. When both are true, the Birthday card (c) and Decorative ribbon (e) are required. The 'first_order' and 'member' attributes may influence including Cookies (b) as a default item. However, items like the Brand sticker (x) are not required and packing them earns no reward. The correct final box must include exactly the items mandated by the attributes, with no extras, as demonstrated by the failed task_success in the case outcome where 'x' was mistakenly included.

## GB07-006

In the gift box packing task, the action 'pack(y)' (adding a Coaster) is consistently executed across multiple scenarios, but it does not contribute to task success. Across five cases (R08, R12, R14, R16, R19), 'y' is added to the box with a reward of 0, indicating it is not a required item for successful completion. The task_success flag remains false in all sealed boxes, suggesting that 'y' is an optional or redundant item. The action is triggered regardless of attributes like 'gift_wrap' (true in R14) or 'member' status, but the final box contents vary, implying 'y' is not a mandatory component of the packing policy. This pattern indicates that 'pack(y)' is a common but non-essential step in the process, often included without affecting the outcome.

## GB07-007

The L1 skill for packing item 'a' (Tea) involves always including it in the box when the 'pack' action is executed, as evidenced by consistent reward points (1) across all cases. This action is universally required, regardless of the order's attributes (birthday, member, first_order, gift_wrap, courier), indicating that 'a' is a mandatory component in every packing scenario. The fixed policy ensures that 'a' is added to the box in every instance, contributing to the final sealed box, even when other items vary based on specific conditions.

## GB07-008

The L1 skill for packing the gift box involves always including item 'b' (Cookies) in the box, as evidenced by all 19 cases where packing 'b' resulted in a reward. This item is consistently required regardless of other order attributes (birthday, member, first_order, gift_wrap, courier), indicating a fixed requirement. The reward for packing 'b' is granted each time it is added, and its inclusion is necessary to meet the task's requirements, even though some final sealed boxes may have included additional items. The skill is defined by the unchanging necessity of 'b' across all observed scenarios, with no dependency on specific attributes.

## GB07-009

When the order is for a birthday (birthday: true), the Birthday card (item c) is always required. Additionally, when gift wrapping is requested (gift_wrap: true), the Decorative ribbon (item e) and Brand sticker (item x) are included. Other items like Tea (a), Cookies (b), and Extra cushioning pad (f) are included based on the customer's membership status (member: true) and whether it's their first order (first_order: true). Successful packing requires including these items when their respective conditions are met, ensuring the box contains exactly the required items before sealing.

## GB07-010

The Tasting sample (item d) is always required when the customer is a member, which is consistently true across all observed cases. In every instance where the customer is a member (all four cases), 'd' was packed, regardless of other attributes like birthday, gift_wrap, or courier. This indicates a fixed requirement for 'd' under the condition of membership, aligning with the policy that items may be required based on up to two attributes (here, membership alone).

## GB07-011

The Decorative ribbon (item 'e') is required when gift wrapping is requested (gift_wrap: true), as evidenced by 9/9 cases where it was packed before sealing and rewarded. This pattern holds across varying birthday, member, first_order, and courier attributes, indicating a direct dependency on gift_wrap for inclusion in the box.

## GB07-012

The L1 skill for packing the gift box involves always including the 'Extra cushioning pad' (item f) as it is consistently packed in all successful episodes and rewarded. Additional items are conditionally added based on order attributes: 'Tea' (a), 'Cookies' (b), 'Tasting sample' (d), and 'Decorative ribbon' (e) are frequently included when 'gift_wrap' is true, while 'Birthday card' (c) is added when 'birthday' is true. The final box must contain exactly one unit of each required item, with no extras, to achieve task_success. Other items like 'Brand sticker' (x) or 'Coaster' (y) are not consistently required across cases.
