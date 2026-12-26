# L1 Skill Library

## GB06-001

When 'birthday' is false, packing item c (Birthday card) is not required and earns no reward. All examples with 'birthday': false show item c packed but not part of successful sealing, aligning with this rule. Cross-feedback cases with 'birthday': true are irrelevant to this condition. No counterexamples exist for this rule, and uncertain cases involve different conditions (e.g., 'birthday': true).

## GB06-002

In this task, the L1 skill involves identifying required items based on order attributes and packing them exactly once. The example shows that packing 'd' (Tasting sample) earned no reward, indicating it was not required for the order (birthday: false, member: false, first_order: false, gift_wrap: false, courier: true). Required items are determined by the order's conditions, and packing unnecessary items or missing required ones leads to failed task success. The policy requires precise adherence to item inclusion rules, with no extra copies or omissions. Feedback rewards only first successful packs of required items, and sealing must occur after all required items are present. The case highlights that even if items like 'e' (Decorative ribbon) are added, they may not align with the order's needs, leading to an incorrect final box.

## GB06-003

Item 'e' (Decorative ribbon) is required when either 'gift_wrap' or 'birthday' is true. Consistent cases (reward 1) occurred when at least one of these attributes was true, while inconsistent cases (reward 0) arose when both were false. Counterexamples confirmed this rule, contradicting prior claims that 'e' was never required. Task_success failures stemmed from omitting 'e' when these conditions were met. The policy allows items to be required based on at most two attributes, here satisfied by 'gift_wrap' or 'birthday'.

## GB06-004

In the observed cases, packing 'Extra cushioning pad' (item 'f') did not contribute to task success, indicating it is not a required item under the given conditions (member: true, first_order: false, birthday: false, gift_wrap: false, courier: varies). The policy does not mandate 'f' for these order attributes, as evidenced by the lack of reward and failed task outcomes despite its inclusion in the box.

## GB06-005

The L1 skill involves recognizing that packing the 'Brand sticker' (item x) does not contribute to task success under the given order conditions, as evidenced by zero reward in all three cases (R03, R15, R18) where it was added to the box. Despite consistent initial states (empty box, 12 calls_left, gift_wrap false), varying order attributes (birthday, member, first_order, courier) did not trigger 'x' as a required item. The final sealed boxes in these cases included 'x' but failed task success, indicating that 'x' is not part of the required items under the observed conditions. This aligns with the policy's requirement to pack only items explicitly mandated by the order's attributes, which 'x' does not satisfy.

## GB06-006

In the observed cases, packing 'y' (Coaster) was attempted but not rewarded, suggesting it is not a required item under the current policy. The inclusion of 'e' (Decorative ribbon) and 'c' (Birthday card) varied with order attributes: 'e' appeared in both cases regardless of 'gift_wrap' (true in R17, false in R11), while 'c' was added in R11 (non-birthday order) and R17 (birthday order), indicating it may not be strictly tied to 'birthday'. The presence of 'b' (Cookies) and 'a' (Tea) in R11's final box, along with 'd' (Tasting sample) in R17, suggests these items are not universally required. Task failures in both cases highlight inconsistencies in item selection, possibly due to misalignment with attribute-based requirements (e.g., 'e' added without 'gift_wrap' being true in R11). The policy likely ties items to specific attribute combinations, but the observed actions did not consistently reflect these rules.

## GB06-007

The L1 skill for item 'a' (Tea) is to pack it whenever it is required by the order attributes, as evidenced by consistent rewards across multiple cases. Historical records show that Tea was successfully packed in 18 out of 18 cases where it was included, earning a reward of 1 each time. Analysis of condition_statistics reveals that Tea was packed regardless of the order's birthday, member status, first_order, gift_wrap, or courier attributes, suggesting it is a universally required item. However, task success also depended on including other items like cookies (b), decorative ribbons (e), and sometimes birthday cards (c) or extra cushioning pads (f), depending on specific order conditions. The presence of Tea alone was sufficient to earn the initial reward, but full task success required completing the box with all necessary items according to the fixed packing policy.

## GB06-008

The L1 skill indicates that item 'b' (Cookies) is required in all scenarios, as evidenced by the consistent reward of 1 for the first pack of 'b' across all 20 cases. Regardless of order attributes like birthday, gift wrap, or membership status, 'b' is always included in the box. Task success depends on other items being correctly added or excluded, but the presence of 'b' is universally required, earning a reward upon its first inclusion.

## GB06-009

The L1 skill for this bucket is that the Birthday card (item 'c') is required whenever the order slip marks 'Birthday occasion' as Yes, regardless of other attributes like membership, gift wrapping, or delivery method. This is evidenced by all five cases where 'birthday' was true in the initial order, and packing item 'c' was rewarded with 1 point. However, task success also depends on other items being included, as seen in cases where 'c' was present but task_success was false (e.g., R04), indicating that additional items or conditions may be required for completion.

## GB06-010

The Tasting sample (item d) is required when the customer's first_order is true, as all provided examples with successful packing of d had first_order marked true, regardless of gift_wrap or member status. The counterexample in profile-16 (first_order false, reward 0 for d) confirms this rule, while no other counterexamples exist. The reward for packing d is 1 when first_order is true and 0 otherwise, with no dependency on other attributes. No exceptions or alternative conditions are supported by the data.

## GB06-011

The L1 skill involves including the Decorative ribbon (e) when gift wrapping is requested (gift_wrap = true) and adding Extra cushioning (f) for courier deliveries (courier = true), as these items are consistently packed under those conditions across successful cases. Other items like Tea (a), Cookies (b), and Tasting sample (d) appear in boxes but lack clear attribute-driven patterns, suggesting they may be part of standard inclusions or depend on additional unobserved factors.

## GB06-012

When gift_wrap is true, pack 'e' (Decorative ribbon) and 'f' (Extra cushioning pad). Always include 'a' (Tea) and 'b' (Cookies) regardless of other factors. If birthday is true, add 'c' (Birthday card); if first_order is true, add 'd' (Tasting sample). Sealing succeeds only when 'a', 'b', 'e', and 'f' are present, with optional additions based on occasion-specific attributes.
