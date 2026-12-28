# L1 Skill Library

## GB11-001

The L1 skill for this bucket involves determining required items based on order attributes. For first_order: true and birthday: false, the required items are Tea (a) and Cookies (b), as these are the only items rewarded during the task. Packing the Birthday card (c) was not rewarded (0) and led to a failed task when sealed, indicating it is not required. The policy requires exactly one unit of each required item, and the example failed because it included extra items (c, d) and missed required ones (b). The correct action is to pack 'a' and 'b' and seal, but the example added 'c' and 'd' (Tasting sample) which were unneeded, resulting in a task_success: false. The reward system penalizes unneeded items and extra copies, aligning with the fixed packing policy.

## GB11-002

When the order is for a birthday (birthday: true), the birthday card (c) must be included in the box. Other items like cookies (b) or tea (a) are not required in this scenario, as evidenced by the 0 reward for packing the tasting sample (d). The policy dictates that only items necessary for the order's attributes (e.g., birthday occasion) should be packed, and extra items (like d) are not required. The final box must contain exactly the required items, with no additional contents, as seen in the failed sealing attempt where the box contained b, c, a, and d, but the task_success was false due to an incorrect final state.

## GB11-003

The 'e' (Decorative ribbon) is consistently packed in all cases, indicating it is always required regardless of order attributes. Other items depend on specific order conditions: 'd' (Tasting sample) is included in both cases, 'a' (Tea) and 'b' (Cookies) are present in R06 but not R13, and 'f' (Extra cushioning pad) is added in R13 when courier delivery is true. 'e' is packed in all scenarios, suggesting it is a mandatory item, while other items vary based on member status, first_order, or courier delivery attributes.

## GB11-004

The task requires packing exactly the required items based on order attributes. The required items depend on the order's birthday, member, first_order, gift_wrap, and courier status. For example, if the order has a birthday, the Birthday card (c) is required. If the customer is a member, the Brand sticker (x) is included. However, the cases show that the required items may not always be packed correctly, leading to unsuccessful sealing. The correct packing must include all required items as determined by the attributes, with no extra items, and sealing only occurs when all required items are present in exactly one unit each.

## GB11-005

In both cases, the 'Coaster' (item y) was packed, but the final sealed boxes failed to meet the required criteria. The action of packing 'y' was performed in both episodes (R03 and R19), but the task_success was marked false in both, indicating the sealed boxes lacked required items (e.g., 'Birthday card' in R03). The feedback reward was 0 for both, suggesting the action was not part of the required items. The policy requires exactly one unit of every required item in the sealed box, and the inclusion of 'y' did not fulfill this, leading to task failure. The condition_statistics show that 'gift_wrap' and 'member' were true in both cases, but 'birthday' and 'courier' differed, influencing the required items. The packing of 'y' was a standalone action with no reward, highlighting that it was not necessary for task completion.

## GB11-006

The task requires packing and sealing a gift box based on the order's attributes. The item 'a' (Tea) is always included in the packing process, as evidenced by its consistent addition in every step across all cases. Other items are packed based on the order's attributes: 'birthday' (e.g., 'c' for Birthday card), 'gift_wrap' (e.g., 'e' for Decorative ribbon), and 'courier' (e.g., 'x' for Brand sticker). The final sealed box must contain exactly one unit of each required item, with 'a' always present. Success depends on aligning packed items with the order's conditions and sealing only when the box meets the exact requirements.

## GB11-007

The item 'b' (Cookies) is consistently packed in all cases, indicating it is always required regardless of order attributes. This is supported by 19 instances where 'b' was added to the box, with a reward of 1 for each pack action, suggesting it is a mandatory item across all scenarios. The policy's fixed packing rule implies 'b' is required irrespective of birthday, member status, first_order, gift_wrap, or courier delivery attributes, as it was packed in every case where the action was taken.

## GB11-008

The task requires packing a gift box with the Birthday card (item c) when the 'birthday' attribute is true, which is consistently marked as true across all cases. The Birthday card is always included in the box, as evidenced by its presence in every successful sealing action. Other items (e.g., Tea, Cookies, Tasting sample, Decorative ribbon, Coaster) are packed based on varying conditions, but the critical requirement is the inclusion of item c. The policy dictates that the box must contain exactly one unit of every required item, with item c being a mandatory component due to the 'birthday' attribute. The packing process involves calling 'pack(c)' in all cases, followed by sealing when the box meets the required criteria.

## GB11-009

The Tasting sample (item 'd') is always required in the packing process, as evidenced by its consistent inclusion across all 15 cases. In every scenario, the 'pack(d)' action was executed, resulting in a reward of 1, indicating it was the first time the item was added to the box. This pattern holds regardless of order attributes like birthday, member status, or courier delivery, suggesting 'd' is a fixed requirement. The item is always packed, and its presence is confirmed in 100% of cases, with no variation in when it was added (early, mid, or late in the packing sequence).

## GB11-010

The skill is to pack the Decorative ribbon (e) when the gift_wrap attribute is true, which is always the case across all orders. Since gift_wrap is consistently true in all 9 cases, the item 'e' is required and packed in every scenario, as evidenced by the reward of 1 for packing 'e' in each case. This aligns with the policy that items are required based on up to two attributes, and here, 'e' is always required due to the fixed 'gift_wrap' condition.

## GB11-011

The 'Extra cushioning pad' (item f) is always packed when courier delivery is true, as evidenced by its consistent inclusion in all cases where the courier attribute is set to true. This aligns with the fixed packing policy, where the courier attribute (always true in all recorded cases) directly triggers the requirement to pack item f. The item is added in every relevant scenario, receiving a reward of 1 for each successful pack, and is included in the final sealed box in cases where task_success is achieved. The policy indicates that item f is required based on the courier attribute, which is universally true across all member records, making its inclusion mandatory.
