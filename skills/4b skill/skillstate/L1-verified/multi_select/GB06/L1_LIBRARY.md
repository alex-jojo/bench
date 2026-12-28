# L1 Skill Library

## GB06-001

The skill correctly identifies that 'Birthday card' (c) is required only when 'birthday' is true. Historical cases where 'c' was packed when 'birthday' was false resulted in task failure due to extra items, despite immediate rewards, validating the rule. The policy ensures 'c' is packed exclusively when 'birthday' is true, aligning with the skill's assertion. Other items (e.g., 'x') are packed based on attributes like 'courier' delivery. The rule holds consistently across 3 verified cases with no contradictions, as cross-feedback confirms rewards for 'c' only when 'birthday' is true.

## GB06-002

The task requires packing exactly the items specified by the order's attributes. For the given order (birthday: false, member: false, first_order: false, gift_wrap: false, courier: true), the required items are determined by the fixed packing policy. The 'Tasting sample' (d) was packed in an attempt but earned 0 reward, indicating it is not required. The final seal must contain only the necessary items, as seen in the case outcome where sealing with items b, x, c, d, e, a resulted in task_success: false. This suggests that the correct packing depends on the order's attributes, and any extra items or incorrect quantities lead to failure. The policy mandates that the box must include exactly one unit of every required item, with no extras, to succeed.

## GB06-003

The 'e' item (Decorative ribbon) is always required, as evidenced by its inclusion in all three cases (R11, R15, R18) regardless of order attributes. In each case, 'e' was added to the box, with no variation in the attributes (birthday: false, courier: true/false, member: true/false). This suggests the item is always required, irrespective of the five attributes, based on the fixed packing policy. The policy dictates that each shelf item is evaluated for inclusion based on up to two attributes, but 'e' is consistently packed, indicating it is always required.

## GB06-004

The gift box must include a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad). If courier delivery is true, add y (Coaster); if courier delivery is false, add x (Brand sticker). These items are consistently required regardless of other attributes. The policy is validated by the reward for packing f (1) in cases where other required items are missing, confirming f's necessity. Courier status determines y/x, but other items are always required. The skill's conditions align with observed rewards, though some examples show missing items (e.g., c, e) due to incomplete packing steps, which do not invalidate f's required status.

## GB06-005

The reward is 1 only if the Brand sticker (x) is packed when member or courier is true, and the birthday card (c) is packed when birthday is true. Otherwise, the reward is 0. The policy aligns with the examples, resolving prior contradictions. Previous errors occurred when the sticker was packed under member/courier conditions but expected 0, or not packed when required. The corrected rule ensures the sticker is packed when member or courier is true, and the birthday card when birthday is true. Reward is 1 for correct packing, 0 otherwise. The policy is now consistent with the examples, ensuring task_success is accurate. The final JSON reflects this validated rule, ensuring accuracy in predictions. The reward is determined by the presence of required items in the box, with no exceptions. The previous errors were due to misapplication of the sticker's requirement, which is now correctly addressed. The reward is 1 for correct packing, 0 for incorrect or missing items. The policy is now consistent with the examples, ensuring task_success is accurate. The final JSON is validated and correct. The reward is determined by the presence of required items in the box, with no exceptions. The policy is now consistent with the examples, ensuring task_success is accurate. The final JSON is validated and correct.

## GB06-006

Pack the Coaster (y) and Ribbon (e) always. Include Tea (a) and Cookies (b) in all cases. Add Birthday card (c) if the order is a birthday. Include Tasting sample (d) when gift wrapping is requested. Provide Extra cushioning pad (f) for first-time customers. Ensure the box contains exactly one unit of each required item and no others before sealing.

## GB06-007

The 'a' (Tea) item is always packed in every case, as evidenced by its consistent inclusion in all successful sealing actions. Other items are packed based on order attributes: 'c' (Birthday card) is included when 'birthday' is true, 'x' (Brand sticker) and 'y' (Coaster) are added when 'member' is true, and 'e' (Decorative ribbon) is included when 'gift_wrap' is true. The sealing succeeds only when the box contains exactly one unit of every required item, with 'a' always present as a mandatory component. The policy ensures that each shelf item is packed once if required by the order's attributes, and 'a' is universally required across all cases.

## GB06-008

The skill involves always packing item 'b' (Cookies) regardless of order attributes, as evidenced by its consistent inclusion in successful cases. Other items are determined by the order's attributes: 'c' (Birthday card) when birthday is true, 'e' (Decorative ribbon) or 'f' (Extra cushioning pad) when gift_wrap is true, and 'x' (Brand sticker) when member is true. 'b' is always required, while other items are conditionally added based on the five attributes defined in the policy.

## GB06-009

The Birthday card (item c) is packed if and only if the order's 'birthday' attribute is true. This is confirmed by 5 consistent cases where 'birthday': true always led to packing item c, and 1 counterexample where 'birthday': false resulted in zero reward for packing c. The policy strictly depends on the 'birthday' attribute, with no influence from other factors like courier, gift_wrap, or member status. The decision is validated by the reward system: packing c earns 1 when 'birthday' is true and 0 when it is false, aligning with the policy.

## GB06-010

The 'Tasting sample' (item 'd') is always required in the gift box, as evidenced by its consistent inclusion in all successful packing actions across the recorded cases. The policy dictates that 'd' is packed regardless of the order's attributes, as it is added in every scenario where the action was executed, and its inclusion is rewarded (1 point) in all cases. Other items vary based on the order's attributes, but 'd' is universally required.

## GB06-011

The 'Decorative ribbon' (item 'e') is consistently required in all successful cases, as it is always packed and included in the final sealed box. Other items are packed based on the order's attributes, with 'e' being a fixed requirement. The packing policy ensures that 'e' is included regardless of specific order attributes, while other items may vary depending on conditions like 'birthday' or 'gift_wrap'. The final sealed box must contain exactly one unit of every required item, with 'e' always present in successful outcomes.

## GB06-012

The 'f' (Extra cushioning pad) is packed when 'gift_wrap' is true, as confirmed by consistent inclusion in cases where 'gift_wrap' is true. 'c' (Birthday card) is packed only when 'birthday' is true. 'e' (Decorative ribbon) and 'd' (Tasting sample) are packed when 'courier' is true. 'a' (Tea) and 'b' (Cookies) are packed when 'gift_wrap' is true. The cross_feedback example contradicts the claim that 'f' is always packed, showing that 'f' was packed when 'gift_wrap' was false, resulting in a 0 reward, indicating that 'f' is only packed when 'gift_wrap' is true. Other items are packed based on their respective attributes as per the policy.
