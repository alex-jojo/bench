# L1 Skill Library

## GB11-001

When first_order is true and gift_wrap is false, packing Tea (a) and Tasting sample (d) is common, but adding Birthday card (c) without a birthday attribute is incorrect. Including Cookies (b) without explicit requirements (e.g., gift_wrap or member status) may lead to task failure. Sealing with incomplete or incorrect items (e.g., missing required items or including unneeded ones) results in task_success false, as seen in cases where sealing after adding b failed. However, when birthday is true, the policy's requirements for Birthday card (c) remain unclear, leading to uncertain outcomes for actions involving c in such scenarios.

## GB11-002

The Tasting sample (d) was required when gift_wrap, first_order, or member was true, as evidenced by rewards in scenarios with those attributes. It was not required when all three were false (e.g., initial example). Birthday card (c) was required when birthday was true. Items like Decorative ribbon (e) likely depend on gift_wrap, and Extra cushioning pad (f) on courier. Brand sticker (x) on member, and Coaster (y) on first_order. The initial exclusion of d was due to none of its conditions being met, while other items were included based on their specific attributes.

## GB11-003

The Decorative ribbon (item 'e') is conditionally required when gift_wrap is true, earning a reward of 1 for its inclusion. However, task success depends on all required items being present, not just 'e'. Counterexamples (e.g., profile-13, profile-25) show that even with 'e' included, missing other items (like 'c' when birthday is true) causes failure. Thus, 'e' is required based on gift_wrap, but other attributes (e.g., birthday) may necessitate additional items. The reward for 'e' aligns with its conditional requirement, but task success requires evaluating all dependencies.

## GB11-004

The L1 skill indicates that packing the Brand sticker (item x) does not contribute to task success under the observed conditions. In both cases, packing x was allowed but earned 0 reward, suggesting it is not a required item based on the order attributes (birthday, member, first_order, gift_wrap, courier). The policy does not mandate x's inclusion regardless of these attributes, and its addition to the box does not align with the required items for task success, as evidenced by the sealed boxes in R01 and R09 containing other items but not x in successful outcomes.

## GB11-005

In cases where gift wrapping is requested (gift_wrap: true), the required items include decorative ribbon (e) and possibly others based on order attributes. However, adding non-required items like coaster (y) results in no reward (0) and task failure, as seen in both R03 and R19. The policy mandates exact inclusion of required items without extras, even if attributes like birthday (c) or first_order are present. Sealing fails when the box contains unneeded items (e.g., y) or missing required ones, despite correct packing of some items. The skill emphasizes strict adherence to required items and avoiding additions not dictated by the order's attributes.

## GB11-006

The packing policy includes Tea (a) in all cases, with Cookies (b) and Tasting sample (d) required when first_order is true. Birthday orders (birthday: true) consistently include the Birthday card (c), while gift_wrap: true adds Decorative ribbon (e). Courier delivery (courier: true) necessitates Extra cushioning pad (f). Member status (member: true) correlates with Brand sticker (x) or Coaster (y) in some cases, but these are not universally required. The presence of multiple items reflects attribute combinations, with first_order being a key driver for core items (a, b, d) and other attributes adding specific accessories.

## GB11-007

The L1 skill involves recognizing that packing item 'b' (Cookies) is consistently rewarded across diverse order attributes, indicating it is a required item under the policy. Despite varying conditions (e.g., birthday, member status, first_order), 'b' was frequently included in successful boxes, suggesting it is a base requirement. However, task success also depended on additional items like 'a' (Tea), 'd' (Tasting sample), or 'f' (Extra cushioning pad), which were contextually added based on attributes like courier delivery or gift wrapping. The reward for 'b' highlights its mandatory inclusion, while other items varied by scenario, aligning with the policy's rule that items may be required based on up to two attributes.

## GB11-008

When the order specifies a birthday occasion (birthday: true), the Birthday card (item c) is required in the gift box. This is consistently rewarded across all cases where the pack action was applied to item c, regardless of other attributes like membership, courier delivery, or gift wrapping. Successful task completion (task_success: true) correlates with including item c, though additional items may vary based on other conditions. However, the presence of item c alone is sufficient to earn the initial reward, and its omission leads to failure, as seen in cases where task_success was false despite other items being packed.

## GB11-009

The Tasting sample (item d) is required when gift_wrap, first_order, or member is true. This aligns with 15 consistent cases where these conditions were met and the reward was 1. The counterexample in profile-01 (where all three conditions were false and reward was 0) supports this rule. Cases like profile-18 and profile-02 confirm that member status alone suffices. The policy remains ambiguous for scenarios without clear triggers, but the core conditions are gift_wrap, first_order, or member being true.

## GB11-010

The Decorative ribbon (item e) is required when the order specifies gift wrapping (gift_wrap is true). This is supported by all 9 cases where packing 'e' was rewarded, each occurring under gift_wrap = true. The presence of 'e' correlates with gift_wrap being true across all observed episodes, and successful task outcomes consistently included 'e' when gift_wrap was true, while failed outcomes often omitted it or included extraneous items.

## GB11-011

The required items are Tea (a), Cookies (b), and Extra cushioning pad (f) in all cases. Additionally, Tasting sample (d) is required when the customer's first_order is true. The presence of other items like Birthday card (c) or Decorative ribbon (e) does not appear to be consistently required based on the observed cases, suggesting they are not mandated by the current policy.
