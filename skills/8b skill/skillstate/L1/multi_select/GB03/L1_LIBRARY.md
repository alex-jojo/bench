# L1 Skill Library

## GB03-001

Packing the Birthday card (item 'c') does not earn a reward in any observed case, indicating it is not a required item under the fixed packing policy. Across four scenarios, 'c' was added to the box but never contributed to task success, suggesting it is optional or not mandated by the order attributes. The reward system explicitly distinguishes required items (earning 1 point on first pack) from unneeded ones (0 points). Since 'c' consistently receives 0 reward, it is not part of the required items for the gift box, regardless of order attributes like birthday, member status, or courier delivery. This aligns with the policy that items are required based on at most two attributes, but 'c' does not meet any such condition in the recorded cases.

## GB03-002

The L1 skill involves packing the 'Tasting sample' (item 'd') when the order attributes do not specify a requirement for it, as evidenced by two historical cases (R01 and R17) where packing 'd' resulted in zero reward. Despite its inclusion in the final sealed boxes, 'd' is not a required item under the fixed policy. Required items instead depend on attributes like 'courier' (present in R17 but absent in R01), with additional items like 'Brand sticker' (item 'x') or 'Coaster' (item 'y') being included based on these attributes. The policy prioritizes items tied to specific order conditions, with 'd' being an optional addition that does not contribute to task success.

## GB03-003

The Decorative ribbon (item 'e') is required when the order is for a birthday (birthday: true) or when courier delivery is selected (courier: true). This is evidenced by three cases where 'e' was packed in scenarios with either attribute: R01 (birthday: true, courier: false), R02 (birthday: false, courier: true), and R17 (birthday: true, courier: true). The reward for packing 'e' was 0 in all instances, indicating it is a required item under these conditions, not an optional addition. No other items were consistently added across all cases, and the fixed policy suggests 'e' is tied to the combination of birthday or courier attributes.

## GB03-004

The L1 skill for packing the gift box involves including the 'Decorative ribbon' (e), 'Brand sticker' (x), 'Cookies' (b), and 'Extra cushioning pad' (f) in all cases, as these items are consistently added across both observed episodes. Additional items like 'Tasting sample' (d) and 'Tea' (a) are included when the order specifies 'courier' delivery (true), which is present in both cases. The 'Birthday card' (c) is added in both instances despite the 'birthday' attribute being false in one case, suggesting it may be required regardless of the occasion or tied to other unspecified factors. The policy requires these items based on up to two attributes, with 'courier' and 'gift_wrap' (always false) influencing the inclusion of non-core items. The 'seal' action is called when the box contains exactly the required items, but task_success remains false in both cases, indicating potential discrepancies in the packing rules or unobserved conditions.

## GB03-005

In all observed cases, packing item 'x' (Brand sticker) is included in the box but does not contribute to task success. Across four episodes (GB03-005), 'x' was added to the box with zero reward, and sealing resulted in task_success: false. This suggests 'x' is not a required item under the fixed policy, despite being packed in every attempt. The action is consistently executed regardless of order attributes (e.g., birthday, member status), but its inclusion does not align with successful task completion. Cases R02, R13, R15, and R17 demonstrate this pattern, where 'x' is added early in the process but the final sealed box lacks the correct items for task_success.

## GB03-006

In all three recorded cases (R01, R09, R19), the action 'pack(y)' (Coaster) was executed with a reward of 0, indicating it was not a required item. Despite varying order attributes (e.g., birthday, member, gift_wrap), 'y' was added to the box in all instances, but the final sealed boxes lacked the correct required items, resulting in task_success: false. This suggests 'y' is not a required item under any conditions, yet it was mistakenly included in all attempts. The policy appears to allow 'y' to be packed regardless of attributes, but it does not contribute to task success, highlighting a discrepancy between action execution and actual requirements.

## GB03-007

Item 'a' (Tea) is always required in the gift box, as evidenced by its consistent inclusion in all successful packing sequences (rewarded steps) across 12/20 cases. This item is packed first in every attempt, indicating it is a mandatory component regardless of order attributes like birthday, gift wrap, or membership status. Other items vary based on specific conditions, but 'a' remains universally necessary.

## GB03-008

The L1 skill for packing item 'b' (Cookies) involves adding it to the box when the 'gift_wrap' attribute is true, as observed in 11 out of 20 cases. Additionally, 'b' is consistently included when 'first_order' is true (5 cases) or 'member' is true (4 cases). However, the primary pattern is that 'b' is required when 'gift_wrap' is true, which aligns with 11 instances where 'gift_wrap' was marked true and 'b' was added. This suggests a direct dependency on the 'gift_wrap' attribute, as it consistently correlates with the inclusion of 'b' across varying other conditions.

## GB03-009

The L1 skill involves packing the 'Birthday card' (item 'c') whenever the order specifies a birthday (birthday: true) and gift wrapping (gift_wrap: true). All observed cases meet these conditions, ensuring 'c' is always included. Other items are added based on varying attributes like courier and member status, but 'c' is consistently required due to the fixed policy linking it to birthday and gift_wrap, which are universally true across all recorded episodes.

## GB03-010

The Tasting sample (item 'd') is always required in the gift box, as evidenced by consistent rewards (1 point) for packing it across all cases. This item is included regardless of other attributes (e.g., birthday, membership, gift wrap), indicating a fixed policy mandating its inclusion. While other items vary based on conditions, 'd' is universally packed first, contributing to the box's initial setup before sealing. Its consistent reward confirms it is a mandatory component of the packing process.

## GB03-011

The L1 skill for packing the gift box involves adding the 'Decorative ribbon' (item e) whenever 'gift_wrap' is marked true, as evidenced by consistent rewards across all five cases where gift wrapping was requested. This action is required regardless of other attributes like birthday, member status, or first_order, as item e was always rewarded when gift_wrap was true. Other items (e.g., 'Birthday card', 'Tea', or 'Brand sticker') vary based on additional attributes, but the inclusion of 'Decorative ribbon' is universally tied to the 'gift_wrap' condition.

## GB03-012

The L1 skill for packing the gift box involves always including the 'Extra cushioning pad' (item 'f') whenever 'gift_wrap' is true, which is consistently the case across all observed episodes. This item is required in every scenario where gift wrapping is requested, regardless of other attributes like birthday, membership, or first_order. While other items (e.g., 'a', 'b', 'd') may vary based on additional conditions, 'f' is reliably added when 'gift_wrap' is true, earning a reward in all instances. The policy ensures 'f' is always included in the box for gift-wrapped orders, aligning with the fixed packing rule that ties specific items to the 'gift_wrap' attribute.
