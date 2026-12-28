# L1 Skill Library

## GB11-001

The L1 skill determines required items based on order attributes. For first_order: true and birthday: false, required items are Tea (a) and Cookies (b), as these are the only items rewarded during the task. Packing unneeded items (e.g., Birthday card c) results in 0 reward and task failure. The policy mandates exactly one unit of each required item; any extra items or missing required items cause failure. When birthday is true, the policy is ambiguous, as some examples reward packing 'c' (Birthday card) while others penalize it, indicating uncertainty in how attributes interact. The reward system strictly penalizes unneeded items and extra copies, aligning with the fixed packing policy. The skill's example only covers first_order: true and birthday: false, leaving other cases (e.g., birthday: true) untested.

## GB11-002

When the order is for a birthday (birthday: true), the birthday card (c) must be included in the box. Other items like cookies (b) or tea (a) are not required in this scenario. However, the policy allows for exceptions where items like the tasting sample (d) may be packed based on additional attributes (e.g., gift_wrap: true or courier: true), as evidenced by the 0 reward for packing d in birthday orders and conflicting counterexamples where d was packed with rewards in non-birthday scenarios. The final box must contain exactly the required items, with no additional contents, as seen in failed sealing attempts where extra items were present.

## GB11-003

The 'e' (Decorative ribbon) is not consistently required across all cases, as evidenced by counterexamples where it was omitted from the final box despite being packed in earlier steps. Other items depend on specific order attributes: 'd' (Tasting sample) is included in some cases but not others, 'a' (Tea) and 'b' (Cookies) vary based on member status and first_order, while 'f' (Extra cushioning pad) is added when courier delivery is true. The claim that 'e' is always required is contradicted by scenarios where it was packed but not retained in the final sealed box, indicating it is not a mandatory item. Rewards for packing 'e' were given in some cases, but this does not confirm its consistent requirement. The policy aligns with conditional packing for most items, with 'e' being an exception due to inconsistent inclusion.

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

The Tasting sample (item 'd') is consistently required in all 15 cases, but the initial claim that it is always added for the first time is incorrect. In 14 cases, 'pack(d)' resulted in a reward of 1 (first-time addition), but one counterexample shows 'd' was packed again (reward 0), indicating it is not always the first item added. The item is always included in the box across all scenarios, confirming its fixed requirement. However, the timing of its addition varies, and the first-time addition is not guaranteed. The policy mandates 'd' as a required item, but its packing order is not strictly tied to any order attributes.

## GB11-010

The skill correctly identifies that the Decorative ribbon (e) is required when gift_wrap is true. Across 9 cases where gift_wrap is true, 'e' was packed and rewarded 1 each time, aligning with the policy. Counterexamples involve cases where gift_wrap is false, leading to 0 reward for packing 'e', which does not contradict the skill's condition. The skill's assertion holds as it only claims 'e' is required when gift_wrap is true, and the counterexamples fall outside this condition. The policy allows 'e' to be required based on up to two attributes, and 'gift_wrap' is the sole trigger here. No contradictions exist within the observed data.

## GB11-011

The 'Extra cushioning pad' (item f) is always packed when courier delivery is true, as evidenced by its consistent inclusion in all cases where the courier attribute is set to true. This aligns with the fixed packing policy, where the courier attribute (always true in all recorded cases) directly triggers the requirement to pack item f. The item is added in every relevant scenario, receiving a reward of 1 for each successful pack, and is included in the final sealed box in cases where task_success is achieved. The policy indicates that item f is required based on the courier attribute, which is universally true across all member records, making its inclusion mandatory.
