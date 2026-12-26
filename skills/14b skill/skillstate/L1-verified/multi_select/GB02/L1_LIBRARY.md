# L1 Skill Library

## GB02-001

The L1 skill involves recognizing that the Birthday card (item c) is required only when the 'birthday' attribute is true, as evidenced by the reward of 1 in profile-15 where birthday was true and item c was correctly packed. However, the presence of cases where item c was packed when 'birthday' was false (profile-22, profile-02) without reward contradicts this, suggesting uncertainty. Task failures may stem from missing items like gift wrap (e) or courier-related items (f) when applicable, though these were inconsistently addressed. The rule remains partially validated but uncertain due to insufficient counterexamples for 'birthday' false scenarios.

## GB02-002

The L1 skill involves recognizing that packing the Tasting sample (item d) is not required based on the order attributes, as evidenced by the zero reward in both cases where it was packed. Analysis of the condition statistics shows that while gift_wrap and birthday varied, the inclusion of item d did not contribute to task success, indicating it is not a required item under the observed conditions. The skill emphasizes avoiding unnecessary items like d and focusing on attributes that determine required items, such as member status, first_order, and courier needs, though specific required items remain context-dependent.

## GB02-003

The inclusion of item 'f' (Extra cushioning pad) is required when courier delivery is true, regardless of other attributes. This is supported by counterexamples (profiles 16, 18, 21, 25, 27, 28, 30) where 'f' earned a reward (1) under courier: true. However, profile-22 introduces uncertainty, as 'f' was rewarded under courier: true but with additional attributes (member: true, first_order: true), suggesting potential ambiguity in the policy. The rule holds in most cases, but exceptions remain unconfirmed due to overlapping attributes.

## GB02-004

The L1 skill involves recognizing that items 'a' (Tea) and 'b' (Cookies) are consistently included in the box across all cases, suggesting they may be required regardless of attributes. Item 'x' (Brand sticker) is added in all cases but does not earn a reward, indicating it might not be required. Items 'e' (Decorative ribbon) and 'f' (Extra cushioning pad) appear in contexts where 'gift_wrap' and 'courier' are true, respectively, while 'y' (Coaster) is included when 'member' is true. However, the inclusion of 'c' (Birthday card), 'd' (Tasting sample), and other items varies, indicating they may be conditionally required based on combinations of attributes like 'birthday', 'first_order', or 'member' status. The policy requires evaluating each item's necessity based on up to two attributes, but the observed cases show inconsistencies, suggesting that further analysis of the packing rules is needed to align with the task's success criteria.

## GB02-005

The L1 skill involves recognizing that the 'Coaster' (y) is sometimes packed but not required by any specific condition, while 'Extra cushioning pad' (f) is added when courier delivery is selected. 'Brand sticker' (x) appears in member cases, and 'Birthday card' (c) is included only when the birthday attribute is true. Items like 'Tea' (a) and 'Cookies' (b) are commonly packed but not tied to explicit conditions. The policy does not require items based on gift wrap, first_order, or member status alone, except for 'x' and 'c' under specific scenarios. The final box must contain exactly one unit of each required item, with no unneeded additions, as seen in failed cases where extra items like 'y' or 'f' were present but task success was not achieved.

## GB02-006

The immediate reward for packing item 'a' (Tea) is 1 if it is the first pack of the required item, regardless of order attributes. Historical errors show that 'a' was rewarded even when gift_wrap and first_order were false, indicating the reward depends solely on being the first pack of 'a', not on specific attributes. The policy prioritizes rewarding the first successful inclusion of 'a', irrespective of other conditions like member status, birthday, or courier delivery. This aligns with the observation that 'a' was consistently rewarded in 9 out of 20 cases, even when other attributes varied. The revised rule discards prior attribute-based conditions and focuses on the first-time packing of 'a' as the sole determinant of reward.

## GB02-007

The L1 skill involves recognizing that item 'b' (Cookies) is consistently packed across all cases, suggesting it is a required item. Other items like 'c' (Birthday card), 'e' (Decorative ribbon), and 'f' (Extra cushioning pad) are conditionally added based on order attributes: 'c' when birthday is true, 'e' when gift_wrap is true, and 'f' when courier is true. The policy requires including 'b' unconditionally, while other items depend on specific attributes, though exceptions exist where additional items may not be required even if attributes are met, indicating the need to verify against the observed data for precise conditions.

## GB02-008

When the order specifies a birthday occasion (birthday: true), the Birthday card (item 'c') is required and must be included in the box. This is evidenced by the consistent reward of 1 for packing 'c' across all cases where 'birthday' was true, regardless of other order attributes like gift_wrap or courier. However, a counterexample exists where 'birthday' was true but packing 'c' yielded a reward of 0, suggesting an unobserved condition or error in the recorded data. Task success also depends on including only required items—cases with extraneous items like 'd' or 'e' failed, emphasizing strict adherence to the policy. The rule remains largely valid but requires further validation due to the conflicting counterexample.

## GB02-009

The L1 skill involves recognizing that the Tasting sample (item 'd') is consistently required in packing scenarios, particularly when gift wrapping is requested (gift_wrap: true), and its inclusion is rewarded regardless of other order attributes. However, task success also depends on including other items like 'a' (Tea), 'b' (Cookies), 'c' (Birthday card), and 'e' (Decorative ribbon) in specific combinations, as seen in successful cases where the box contained exactly these items. The presence of 'd' is critical, but additional items vary based on conditions like birthday, courier delivery, or first_order status, indicating that 'd' is required under at least one attribute condition (e.g., gift_wrap) while other items depend on overlapping attributes.

## GB02-010

The L1 skill is that the Decorative ribbon (item 'e') is required whenever the order specifies gift wrapping (gift_wrap is true), regardless of other attributes like birthday, member status, first order, or delivery method. This pattern is consistently observed across all cases where the pack('e') action was successful, as all such cases had gift_wrap set to true, while other attributes varied.

## GB02-011

The L1 skill involves recognizing that packing 'Extra cushioning pad' (item 'f') is consistently rewarded across diverse order scenarios, but task success depends on including additional items based on order attributes. For example, when 'gift_wrap' is true, 'Decorative ribbon' (e) and 'f' are often present, while 'Birthday card' (c) appears in birthday orders. However, successful sealing requires exact item combinations: in cases where 'f' was packed but task_success was false, other items like 'Brand sticker' (x) or missing 'Birthday card' (c) in birthday orders likely caused failures. The skill emphasizes correlating item inclusion with attributes like birthday, gift_wrap, and first_order, even when the policy isn't explicitly stated.
