# L1 Skill Library

## GB10-001

The L1 skill involves packing the Birthday card (item 'c') only when the 'birthday' attribute is true, but observed cases show that packing 'c' did not earn a reward (reward=0) in both instances, suggesting it may not be a required item. The final sealed boxes included additional items like 'a' (Tea), 'y' (Coaster), and 'e' (Decorative ribbon), indicating that 'c' is not a mandatory component. The policy requires evaluating each shelf item based on at most two attributes, but the data shows no consistent pattern linking 'c' to specific conditions. Thus, the skill is to avoid packing 'c' unless explicitly required by the order attributes, which are not clearly defined in the provided examples.

## GB10-002

When the order specifies a birthday (birthday: true), the birthday card (item 'c') is required. The Tasting sample (item 'd') is packed in both cases but does not contribute to task success, suggesting it may not be required. Items like 'a' (Tea), 'b' (Cookies), and 'y' (Coaster) are inconsistently included across cases, indicating their inclusion depends on additional factors like courier delivery (courier: true in R11) or first_order status (first_order: true in R11). However, the final sealed boxes in both cases fail task_success, implying that the required items may include 'c' (birthday card) and possibly 'a' (Tea) or 'b' (Cookies) based on membership or delivery type, but the exact policy remains ambiguous due to conflicting outcomes.

## GB10-003

When gift_wrap is false, the Decorative ribbon (item 'e') is not required, as evidenced by the zero reward for packing it in case GB10-003. This aligns with the policy that items are required based on up to two attributes, and since gift_wrap is false, 'e' does not belong in the box. The final sealed box in this case included 'e' but failed to earn a reward, confirming its unnecessary inclusion under these conditions.

## GB10-004

The L1 skill involves packing the 'Extra cushioning pad' (item f) as part of the box preparation, but it is not a required item since it earns no reward. This action is consistently performed across different member statuses (true and false) and first_order conditions, indicating it may be included by default. However, the final sealed box contains additional items varying by case, suggesting other items are conditionally required based on attributes like membership or gift wrapping, which are not explicitly tied to item f. The reward for packing f is zero, implying it is not essential for task success, yet it is always added, possibly as a standard packing step.

## GB10-005

Packing item 'x' (Brand sticker) is not required under any observed conditions, as it was added without earning a reward in both cases (R07 and R20). The final sealed boxes included 'x' but were marked as task_success: false, indicating incorrect item inclusion. This suggests 'x' is not a required component for gift box packing, regardless of attributes like birthday, gift_wrap, or membership status. The observed pattern shows 'x' was mistakenly added in both scenarios, with no reward for its inclusion, reinforcing its non-essential role in the packing policy.

## GB10-006

The L1 skill involves packing item 'y' (Coaster) in all observed cases, but this action does not contribute to task success, as indicated by zero rewards. Despite varying order attributes (birthday, gift_wrap, etc.), 'y' is consistently added, suggesting it is not a required item under any condition. The correct items depend on other attributes, but the policy does not specify 'y' as mandatory, leading to incorrect final boxes when 'y' is included. The skill highlights that 'y' is never required, and its inclusion results in failed task outcomes, emphasizing the need to exclude it from the box.

## GB10-007

Item 'a' (Tea) is always required in the packing process, as evidenced by the consistent reward (reward: 1) for packing it in all 19 historical cases. This pattern holds regardless of order attributes like birthday, gift_wrap, or member status, indicating a universal requirement for 'a' across all scenarios. The fixed policy ensures 'a' is included in every valid box, with no exceptions observed in the provided data.

## GB10-008

Packing Cookies (item 'b') yields a reward of 1 when included in the box, regardless of gift_wrap status. Historical data shows 'b' is consistently rewarded (10 times) when added, despite contradictions in some cases. The immediate reward is 1 if 'b' is packed, as evidenced by repeated successful outcomes where it was included, even when gift_wrap was false.

## GB10-009

The Birthday card (item 'c') is always required when the order specifies a birthday occasion (birthday: true) and gift wrapping (gift_wrap: true), regardless of member status or courier type. This is evidenced by five successful pack actions for 'c' in scenarios where both birthday and gift_wrap were true, each earning a reward of 1. The inclusion of 'c' aligns with the fixed packing policy for birthday-themed gift wrapping, as observed in cases R01, R03, R07, R13, and R17. Other items follow different rules based on other attributes.

## GB10-010

The Tasting sample (item 'd') is always included in the box for store members (member: true), as evidenced by all successful packing actions (reward 1) in cases where the customer was a member. This pattern holds across varying attributes like birthday, gift_wrap, and courier, indicating that membership status alone triggers the requirement for 'd'. However, the policy does not specify behavior when member is false, and cases where members are absent are not observed in the dataset. The cross_feedback example, where 'd' was packed when member was false and earned reward 0, does not contradict this claim, as the claim only addresses membership status, not its absence.

## GB10-011

The L1 skill for packing the gift box requires adding the Decorative ribbon (item 'e') whenever 'gift_wrap' is true, as evidenced by four successful cases (R13, R14, R17, R18) where this item was rewarded (reward=1) and included in the final sealed box. This pattern holds across all scenarios where 'gift_wrap' is true (all cases), regardless of other attributes like 'birthday' or 'courier'. The policy mandates 'e' as a required item for gift wrapping, aligning with the fixed packing rule observed in the historical records.

## GB10-012

The 'Extra cushioning pad' (item 'f') is always included in the gift box, regardless of the order attributes, as it is consistently packed and added to the box in all observed cases, earning a reward each time. This pattern holds across all 14 members, with 'f' being packed in every instance and present in the final sealed box, indicating it is a fixed requirement under the store's packing policy.
