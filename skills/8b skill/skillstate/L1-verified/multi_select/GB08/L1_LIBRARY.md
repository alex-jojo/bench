# L1 Skill Library

## GB08-001

When the birthday is true, the Birthday card (item 'c') is required and packing it earns a reward of 1. When birthday is false, packing 'c' results in zero reward, indicating it is not required. This aligns with the counterexample (profile-23) where birthday: true and 'c' was rewarded, contradicting the original claim's conditions. The in_bucket example (profile-04) with birthday: false confirms 'c' is excluded. Thus, the rule hinges on the birthday attribute, not other factors like member, first_order, or gift_wrap. The final sealed box must include 'c' only when birthday is marked true, ensuring task success by matching the required items to the order's occasion.

## GB08-002

The L1 skill involves packing the Tasting sample (item 'd') in all observed cases, despite its reward being zero, indicating it is not a required item. However, the final sealed boxes consistently include 'd', suggesting a policy that mandates its inclusion regardless of order attributes. This discrepancy implies that 'd' is always added, but the reward system does not recognize it as a required item, possibly due to policy design or incorrect feedback. The skill requires recognizing that 'd' is always included, even though its packing does not earn a reward, and aligning this with the final box composition across varying order attributes.

## GB08-003

The L1 skill involves packing 'e' (Decorative ribbon) when 'gift_wrap' is true, but it is not a required item as evidenced by zero reward in all cases. The correct items depend on attributes like 'birthday' and 'member', with 'e' never being required. Historical records show 'e' was added without reward, indicating it is not part of the required packing list, while other items like 'a' (Tea), 'b' (Cookies), 'c' (Birthday card), 'd' (Tasting sample), 'f' (Extra cushioning pad), and 'x' (Brand sticker) were included in successful attempts, though task_success remained false due to incorrect final boxes.

## GB08-004

The L1 skill involves packing the 'Extra cushioning pad' (item 'f') in all observed cases, but it is never rewarded, indicating it is not a required item. The fixed packing policy requires items based on up to two attributes: 'gift_wrap' (true in one case) and 'member' (true in two cases). Items like 'Brand sticker' (x) and 'Decorative ribbon' (e) are consistently added when 'gift_wrap' is true, while 'Tea' (a) and 'Cookies' (b) appear in final boxes when 'member' is true. However, the final sealed boxes often contain extra items (e.g., 'f') and fail task_success, suggesting the policy prioritizes certain items over others, with 'f' being an optional additive rather than a required component.

## GB08-005

The Brand sticker (item x) is not required in any observed scenarios, as adding it to the box did not result in a reward across three cases (R03, R07, R13). Despite being packed in all instances, its inclusion was not part of the correct item set for successful task completion. The reward remained 0 in each case, indicating that x is not a required item under the observed conditions (e.g., gift_wrap: true/false, member: true/false, etc.).

## GB08-006

The Coaster ('y') is never required in any packing scenario. Packing 'y' consistently results in a reward of 0, indicating it is not a required item under any of the observed order attributes (birthday, member, first_order, gift_wrap, courier). Historical attempts show 'y' was added in all four cases, but the final sealed boxes failed task_success, suggesting 'y' is not part of the required items. The policy dictates that 'y' should be excluded from the box, and its inclusion is an error, as it does not align with any required condition.

## GB08-007

The L1 skill for packing the gift box involves always including item 'a' (Tea) as it is consistently rewarded across all cases. However, the final success of sealing the box depends on including additional items based on the order's attributes (e.g., gift wrap, birthday, member status). While 'a' is universally required, other items are conditionally added according to the specific order parameters, ensuring the box contains exactly the required items for the task to succeed.

## GB08-008

The L1 skill involves packing item 'b' (Cookies) as a required component in every scenario, as evidenced by consistent reward (1 point) across all 20 cases where it was packed. This item is always included in the final successful boxes, regardless of other attributes, indicating it is a mandatory component of the gift box under the fixed packing policy. The reward for packing 'b' is guaranteed, and its inclusion is necessary for task success, though additional items may also be required based on other conditions.

## GB08-009

The Birthday card (item 'c') is always required when the order is marked for a birthday (birthday: true), regardless of other attributes like gift wrapping or courier delivery. This is evidenced by three cases where 'c' was successfully packed and rewarded when birthday was true, even when gift_wrap was false (R15) or courier was true (R09). The fixed policy ensures 'c' is included in the box for all birthday orders, aligning with the observed pattern across member and non-member customers with varying first_order and courier preferences.

## GB08-010

The L1 skill involves always packing the Tasting sample (d) first, as it is included in all successful attempts. Tea (a) and Cookies (b) are consistently added across all cases. When gift wrapping is required (gift_wrap: true), the Decorative ribbon (e) and Extra cushioning pad (f) are included. For birthday orders (birthday: true), the Birthday card (c) is added. These patterns align with the observed outcomes, where gift_wrap and birthday attributes determine additional items, while member status and courier delivery do not directly influence the selection. The fixed policy ensures these items are packed based on the combination of gift_wrap and birthday flags, with no dependency on first_order or courier status.

## GB08-011

The decorative ribbon (item e) is required when gift_wrap: true and courier: false, regardless of other order attributes. This is evidenced by six historical episodes where packing e was rewarded with gift_wrap: true and courier: false, but contradicted by one counterexample where gift_wrap: true and courier: true resulted in a reward of 0. The policy consistently associates e with gift_wrap and excludes it when courier is true, ensuring it is included only for gift wrapping with pickup (courier: false).

## GB08-012

The Extra cushioning pad (item 'f') is included in the box only when courier delivery is true. All recorded attempts to pack 'f' under courier: true received a reward of 1, while attempts under courier: false resulted in 0, indicating conditional inclusion based on the courier attribute. No counterexamples within the provided data challenge this pattern, though external cases with courier: false may exclude 'f' without reward. The reward for 'f' is reliably tied to its inclusion when courier is true, with no evidence of exceptions in the given historical records.
