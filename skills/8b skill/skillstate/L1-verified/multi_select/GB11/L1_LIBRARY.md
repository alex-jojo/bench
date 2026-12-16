# L1 Skill Library

## GB11-001

When birthday is false and gift_wrap is false, packing 'c' yields 0 reward and is not required. This matches R04, where 'c' was packed but task_success failed. The policy implies 'c' is only required if birthday or gift_wrap is true. Cross-feedback in R09 (birthday/gift_wrap both true) shows 'c' earns 1 reward, supporting conditional dependency on these attributes. No other conditions are definitively linked to 'c' packing rewards. The rule excludes 'c' under the specified false attributes, aligning with observed 0 reward and failed task_success in R04. Other scenarios remain unobserved and thus uncertain. Counts: consistent=1, contradicted=0, unknown=1. In_bucket: 'c' packed with 0 reward. Cross_feedback: 'c' packed with 1 reward when both attributes are true. No exceptions or additional conditions are inferred. Reward depends solely on birthday and gift_wrap attributes for 'c'.

## GB11-002

When gift_wrap is false and birthday is true, the tasting sample (d) is not required. In this case, packing 'd' resulted in no reward, indicating it was unnecessary. The correct items (b, c, a) were included, but the final box failed to seal successfully, suggesting additional items or incorrect quantities were present. This aligns with the policy that items are required based on at most two attributes, and 'd' is excluded when gift_wrap is false. The failure to seal highlights that the box must contain exactly the required items without extras, even if some actions (like packing 'd') are incorrectly performed.

## GB11-003

Packing item 'e' (Decorative ribbon) earns a reward (reward=1) only when 'gift_wrap' is true, as evidenced by counterexamples where it was required under this condition. In contrast, attempts with 'gift_wrap' false (e.g., R06, R13) yielded reward=0, indicating it is not required otherwise. The exact dependency is solely on 'gift_wrap', with no clear influence from other attributes like member, first_order, birthday, or courier. This aligns with the fixed policy where 'e' is conditionally required based on 'gift_wrap' being true.

## GB11-004

The L1 skill for this bucket involves packing the Brand sticker (item x) in both cases (R01 and R09) despite it not earning a reward (reward: 0), indicating it may not be a required item. The final sealed boxes included x alongside other items like 'a' (Tea), 'b' (Cookies), and 'd' (Tasting sample), suggesting these items are consistently required. Gift wrap (gift_wrap) appears to influence additional items: R09 (gift_wrap: true) included 'e' (Decorative ribbon), while R01 (gift_wrap: false) included 'f' (Extra cushioning pad). The required items likely depend on combinations of attributes like member status, first_order, and gift_wrap, but the exact rules are not explicitly defined in the data. The policy requires evaluating each shelf item based on up to two attributes, with x being packed in both cases but not rewarded, implying it may be optional or context-dependent.

## GB11-005

The L1 skill involves packing the Coaster ('y') when 'gift_wrap' is true, as evidenced by both cases (R03 and R19) where it was added to the box. However, this action alone does not ensure task success, as both episodes failed to meet the required final box configuration. The reward for packing 'y' was 0 in both cases, indicating it is not a required item under the fixed policy. Task success depends on including additional items like the Birthday card ('c') when 'birthday' is true (R03), but these were not consistently packed. The policy requires evaluating shelf items based on at most two attributes, with 'gift_wrap' and 'birthday' being critical factors. The Coaster's inclusion aligns with 'gift_wrap' but does not substitute for other required items, highlighting the need for conditional item selection based on order attributes.

## GB11-006

Packing item 'a' (Tea) is always required, regardless of other attributes. It is consistently added to the box in all cases where it is packed, earning a reward each time. The success of the final seal depends on additional items, but 'a' is a mandatory component in every valid packing sequence.

## GB11-007

Pack item 'b' (Cookies) in all cases as it is always required, and include other items based on specific attributes like gift_wrap and birthday. The reward for packing 'b' is consistently granted across all scenarios, indicating its universal necessity. Other items, such as 'c' (Birthday card) or 'x' (Brand sticker), are conditionally added depending on attributes like 'birthday' or 'gift_wrap', but 'b' is universally required regardless of these factors.

## GB11-008

The L1 skill is to pack the 'Birthday card' (item 'c') when the order specifies a birthday (birthday: true), regardless of other attributes like membership, gift wrapping, or delivery type. This is evidenced by 6/6 successful cases where 'c' was added to the box and rewarded, all occurring in birthday orders. The fixed policy requires 'c' for birthday occasions, as no cases with birthday=true omitted 'c' without penalty. Other items vary based on additional conditions, but 'c' is consistently mandated by the birthday flag.

## GB11-009

The L1 skill for this bucket is to always pack the Tasting sample (item 'd') as part of the gift box, regardless of the order attributes. This action is consistently rewarded across all cases, indicating it is a required item in every packing scenario. Other items may vary based on additional conditions, but 'd' is universally included.

## GB11-010

The Decorative ribbon (item 'e') is required when gift wrapping is enabled, which is always true in the observed cases. Since gift_wrap is consistently marked true across all orders, 'e' is always included in the box. This item is packed once per order, and its inclusion is rewarded, though final success depends on additional required items not specified here. The fixed policy ensures 'e' is added when gift_wrap is true, aligning with the observed pattern of reward and inclusion in all episodes.

## GB11-011

The L1 skill for packing requires adding the 'Extra cushioning pad' (item f) whenever courier delivery is selected, as evidenced by all successful episodes where courier: true included item f. This is a fixed policy, with item f always required for courier orders regardless of other attributes. Item f was packed in 7/7 cases with courier: true, earning a reward in each instance, and was never added when courier: false. The policy ensures cushioning for courier shipments, with no variation in requirements across member, birthday, or first_order status.
