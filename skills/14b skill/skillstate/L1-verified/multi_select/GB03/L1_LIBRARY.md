# L1 Skill Library

## GB03-001

The L1 skill identifies that packing 'Birthday card' (item 'c') is conditionally required when the order's 'birthday' attribute is true, as seen in cases where 'birthday' was true and 'c' was packed (e.g., R01, R06, R07). However, task success was consistently false in these cases, indicating that 'c' alone is insufficient. Cross-feedback shows that while 'c' earned a reward of 1 in some instances (e.g., profile-09, profile-29), task success required additional items not explicitly tied to 'birthday' alone. The policy likely mandates 'c' when 'birthday' is true but requires other items (e.g., 'y', 'f', or 'a') based on unobserved combinations of attributes like 'first_order', 'member', or 'courier'. The absence of clear rules and variable success despite 'c' being present highlights the need to evaluate item requirements holistically against the full order context, not in isolation.

## GB03-002

The L1 skill involves analyzing order attributes and historical outcomes to determine required items. 'Extra cushioning pad' (f) is critical for success, as its absence causes failure. 'Tasting sample' (d) is not strictly tied to 'birthday' (e.g., profile-30, profile-06 show rewards when 'birthday' is false). 'Birthday card' (c) is often included when 'birthday' is true. 'Gift_wrap' being false may conditionally exclude items like 'Decorative ribbon' (e) or 'Coaster' (y), but this remains uncertain. Rewards are given for correct inclusions (e.g., 'd' in profile-21) and penalties for missing required items (e.g., missing 'f' in R01). The policy requires strict adherence to unspoken rules, with 'd' sometimes packed regardless of 'birthday' status, leaving its inclusion ambiguous without explicit conditions.

## GB03-003

Item 'e' (Decorative ribbon) is required when 'gift_wrap' is true, earning a reward of 1 for the first pack in such cases. In examples with 'gift_wrap': true (e.g., profile-09, profile-14), packing 'e' earned reward 1, while in cases with 'gift_wrap': false (e.g., R01, R02, R17), 'e' was not required, resulting in 0 reward. The initial hypothesis incorrectly assumed 'e' was never required, but cross_feedback shows it depends on 'gift_wrap'. Task success remains ungraded in these examples, but the reward aligns with this condition.

## GB03-004

Packing 'Extra cushioning pad' (item f) is not required under the observed order conditions (birthday: false or true, member: false, first_order: false, gift_wrap: false, courier: true), as evidenced by zero reward in both cases (R02 and R17). While the action was allowed, it did not contribute to task success, indicating that item f is either optional or not aligned with the packing policy for these scenarios. The presence of f in the box did not trigger success, even when combined with other items like Tea (a), Tasting sample (d), or Decorative ribbon (e), suggesting that required items depend on unmet conditions or missing components not captured here.

## GB03-005

The L1 skill identifies that the Brand sticker (item x) is **never required** in the packing policy based on the observed cases. Across all four cases (R02, R13, R15, R17), packing 'x' resulted in zero reward and task failure, indicating it is not part of the correct box configuration. The policy does not conditionally require 'x' for any combination of order attributes (birthday, member, first_order, gift_wrap, courier), as it was packed in both birthday=true and birthday=false scenarios without success. The correct items are determined by other factors not involving 'x', and its inclusion consistently disrupted task success.

## GB03-006

The L1 skill involves recognizing that packing the Coaster (item `y`) is not required under the store's policy, as evidenced by the zero reward in all three cases where it was added. Despite varying order attributes (e.g., `birthday`, `gift_wrap`, `member`), the Coaster was included in the box but did not contribute to task success, indicating it is not a mandatory item under the current packing rules. The policy likely requires items like `c` (Birthday card) for birthdays, `e` (Decorative ribbon) for gift wrapping, and others based on specific conditions, but the Coaster is not among them. This aligns with the observation that sealing the box with or without the Coaster did not achieve task success, highlighting that only items explicitly required by the policy (e.g., based on `birthday`, `gift_wrap`, or `first_order`) should be included.

## GB03-007

The L1 skill for this bucket involves recognizing that the items 'a' (Tea) and 'b' (Cookies) are consistently required in all successful cases, as they appear in every successful sealed box. Additionally, when the order includes 'gift_wrap' as true, the presence of 'c' (Birthday card) and 'e' (Decorative ribbon) is associated with successful outcomes when 'birthday' is also true. However, when 'gift_wrap' is true but 'birthday' is false, the inclusion of 'f' (Extra cushioning pad) correlates with successful cases, particularly when 'courier' delivery is selected. This suggests that 'a' and 'b' are universally required, while 'c', 'e', and 'f' are conditionally added based on the interplay of 'gift_wrap', 'birthday', and 'courier' attributes, with 'f' being more prevalent in courier-based deliveries.

## GB03-008

The L1 skill identifies that packing item 'b' (Cookies) is rewarded in all observed cases, indicating it is a required component under the store's policy. However, task success depends on additional factors beyond just including 'b', such as the presence of other items like 'c' (Birthday card) or 'e' (Decorative ribbon) when gift wrapping or birthday attributes are true. The data shows 'b' is consistently packed in successful outcomes, suggesting it is required when gift_wrap is true or in birthday orders, though further analysis of item combinations and attribute interactions is needed to define precise conditions.

## GB03-009

The L1 skill for this bucket is to recognize that packing the **Birthday card (item 'c')** is required whenever the order's **birthday** attribute is true, regardless of other factors like membership, first_order, or courier status. This is evidenced by the consistent reward of 1 for packing 'c' in all 5 cases where birthday was true, even when other attributes (e.g., member, first_order, courier) varied. The policy aligns with this: the Birthday card is explicitly tied to the 'birthday' condition, and its inclusion in the box is rewarded when the order is marked for a birthday. Other items (e.g., 'e', 'b', 'a') may depend on additional attributes, but the critical pattern here is the mandatory inclusion of 'c' when birthday is true, as seen in successful task completions (e.g., R03, R05, R11) and the failure of cases with extraneous items (e.g., R13, R19).

## GB03-010

The L1 skill indicates that the Tasting sample (item d) is required in the box when the order specifies gift wrapping (gift_wrap: true). Historical records show that in all successful cases where the task was completed correctly, item d was included, particularly when gift_wrap was true. However, in some cases where gift_wrap was false, item d was still added, but task success depended on other factors. The consistent presence of d in successful outcomes suggests it is a critical component when gift wrapping is requested, aligning with the policy that gift_wrap being true necessitates including d. Other attributes like courier or first_order may influence additional items, but d is primarily tied to gift_wrap.

## GB03-011

The L1 skill involves identifying required items based on order attributes: pack 'e' (Decorative ribbon) when gift_wrap is true, 'c' (Birthday card) when birthday is true, and include 'a' (Tea) or 'd' (Tasting sample) based on first_order or member status. Seal only when all required items are present, ensuring no extras. Reward is earned for first-time packing of required items, and task success depends on matching the exact required set. The counterexample confirms that 'e' is not packed when gift_wrap is false, aligning with the rule.

## GB03-012

The L1 skill involves recognizing that packing the Extra cushioning pad (item 'f') is required when gift wrapping is enabled, which is consistent across all cases. However, successful task completion also depends on including other items based on order attributes: Birthday cards (item 'c') are needed for birthday orders, while other items like Tea (item 'a') and Cookies (item 'b') may be required for non-birthday orders. The presence of 'f' alone is insufficient for success; the final box must contain all required items as dictated by the order's specific attributes (e.g., birthday, first_order, member status) alongside 'f' to achieve task_success.
