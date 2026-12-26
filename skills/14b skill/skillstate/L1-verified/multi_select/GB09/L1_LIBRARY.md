# L1 Skill Library

## GB09-001

The L1 skill identifies that packing the Birthday card (item 'c') is conditionally required when the order's 'birthday' attribute is true, as observed in case R04 where 'birthday' was true and 'c' was added to the box. However, successful task completion requires more than just 'c'—additional required items (like 'a' Tea, 'b' Cookies, 'e' Decorative ribbon, or 'x' Brand sticker) must also be included, as evidenced by the failed task_success outcomes in both R04 and R07 despite 'c' being present. The reward of 0 for packing 'c' indicates it was not the first required item in those contexts, suggesting other attributes (e.g., 'gift_wrap' or 'first_order') may influence item requirements, though no clear pattern emerged from the observed cases.

## GB09-002

The L1 skill identifies that packing items a (Tea) and b (Cookies) is consistently required across all cases, while item c (Birthday card) is included when the order's birthday attribute is true. Item d (Tasting sample) was packed in all cases but did not contribute to task success, suggesting it may not be required. Other items like e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), and y (Coaster) vary in inclusion and are not consistently linked to task success. The policy requires exactly one unit of required items without extras, and their selection depends on order attributes such as birthday and gift_wrap, though the observed cases did not achieve correct final boxes.

## GB09-003

The L1 skill identifies that packing item 'e' (Decorative ribbon) is required only when 'gift_wrap' is true, as evidenced by a counterexample (profile-27) where it was rewarded under that condition. In cases where 'gift_wrap' was false (R04, R09, R16), 'e' was incorrectly added, leading to failed seals. Other items like 'c' (Birthday card) align with 'birthday' being true, while 'x' (Brand sticker) may correlate with 'member' being true. The policy mandates strict adherence to order attributes, not item names, to determine inclusion. Extra items like 'f' or 'y' lack explicit conditions and are excluded unless justified by attributes. The skill emphasizes verifying each item against specific attributes (e.g., 'gift_wrap', 'birthday', 'member') to ensure compliance with the packing policy.

## GB09-004

The L1 skill involves recognizing that items are required based on specific order attributes. For 'f' (Extra cushioning pad), the reward indicates it is required when courier delivery is true, regardless of gift_wrap status. Counterexamples show 'f' earned reward 1 under courier: true in multiple scenarios, contradicting prior claims. Items like 'y' (Coaster) were consistently included, while others varied. The policy requires including 'f' only when courier is true, aligning with observed rewards. Other items may depend on attributes like gift_wrap or first_order, but 'f' is explicitly tied to courier status. The presence of 'f' in the box is mandatory for courier orders, and its absence leads to task failure despite correct actions for other items.

## GB09-005

The L1 skill indicates that packing the Brand sticker (item x) does not contribute to task success, as evidenced by zero reward in all four cases. The required items depend on order attributes like birthday, gift_wrap, and first_order, but none of the sealed boxes in these cases included the correct combination. For example, in cases with birthday: true, the box lacked essential items like 'c' (Birthday card) or 'e' (Decorative ribbon) when gift_wrap was true. The policy requires items based on specific conditions, which were not met in these attempts, leading to failed task outcomes despite including item x.

## GB09-006

In the observed cases, packing the 'Coaster' (item y) was attempted under varying conditions where the customer had their first order (first_order: true), but other attributes like membership, courier delivery, and gift wrapping varied. Despite adding 'y' to the box, the task failed to seal successfully, indicating that 'y' alone was insufficient. The required items likely depend on other order attributes (e.g., gift_wrap, member status) not fully met in these cases. Feedback rewards were zero, suggesting 'y' was not a required item in the final box for these scenarios, and additional items based on the order's specific conditions were missing.

## GB09-007

The L1 skill involves recognizing that item 'a' (Tea) is consistently required in the packing process across multiple scenarios, as evidenced by its frequent inclusion in successful task outcomes. Historical records show that 'a' was packed in 100% of cases where it contributed to a successful task, indicating it is a core component of the packing policy. However, its inclusion alone does not guarantee success, as some cases with 'a' failed due to missing other required items (e.g., 'c' for birthdays or 'e' for gift wrap). The skill requires identifying 'a' as a mandatory item under the store's fixed policy, while also recognizing that additional items may be conditionally required based on attributes like 'birthday' or 'gift_wrap'.

## GB09-008

The reward is 1 when the action packs a required item (Tea, Cookies, or Extra cushioning pad) for the first time, regardless of other items in the box. The presence of non-required items like d or e does not invalidate the reward. In the error case, packing Cookies (b) completes the second required item, earning 1 as the first successful pack of b. The prior incorrect rule mistakenly excluded extras, but test cases confirm that required items alone determine the reward, allowing extras without penalty.

## GB09-009

The L1 skill involves identifying that the Birthday card (c) is required when the order marks 'Birthday occasion' as true, Decorative ribbon (e) is needed for 'Gift wrapping' being true, and Extra cushioning pad (f) is required for courier delivery. These items are consistently added when their corresponding attributes are true, as evidenced by the rewarded pack actions and successful task completions in cases where these conditions were met. Other items like Tea (a) and Cookies (b) are not consistently required across all scenarios, suggesting they are not tied to specific attributes in the packing policy.

## GB09-010

Packing the Tasting sample (item d) is rewarded only when the customer is a store member, regardless of other attributes like birthday or gift_wrap. Historical data shows that all in_bucket examples where d was rewarded had member: true, while counterexamples with member: false resulted in 0 reward for packing d, confirming membership as the determining factor.

## GB09-011

Packing 'e' (Decorative ribbon) is rewarded when it is required by the order's attributes, particularly when gift_wrap is true (observed in all 4 cases). However, task success depends on including exactly the required items (e.g., 'a', 'b', 'c', 'd' in some cases) and excluding unneeded items like 'y' (Coaster) or 'f' (Extra cushioning pad), as seen in R11's failed outcome. The policy links item inclusion to order attributes (e.g., gift_wrap, birthday, first_order), but no single attribute universally dictates 'e's inclusion. All successful cases had gift_wrap: true and member: true, but birthday and first_order varied, suggesting other factors determine the full required set.

## GB09-012

The L1 skill involves recognizing that 'Extra cushioning pad' (item f) is required exclusively when courier delivery is selected (courier: true). All observed successful cases with courier: true included item f, earning 1 reward, while the counterexample (courier: false) packing item f resulted in 0 reward, confirming the policy. No other conditions (e.g., birthday, gift_wrap) directly affect item f's inclusion. Other items (e.g., 'Brand sticker') are irrelevant here, as their presence in failed cases does not contradict this rule. The condition remains strictly tied to courier delivery status.
