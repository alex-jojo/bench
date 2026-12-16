# L1 Skill Library

## GB01-001

The inclusion of 'd' (Tasting sample) is required when the customer is a member (member: true) and it is their first order (first_order: true), regardless of other attributes. This is supported by counterexamples where these two conditions were met, resulting in a reward for packing 'd', while the original case lacked both conditions, leading to zero reward. Other attributes (birthday, gift_wrap, courier) do not influence 'd' inclusion. The reward for packing 'd' depends solely on member and first_order status, not on task success or final box configuration.

## GB01-002

When gift wrapping is requested (gift_wrap=true), the Decorative ribbon (e) is required. The required items are Tea (a), Cookies (b), Extra cushioning pad (f), Brand sticker (x), and Coaster (y) when the customer is a member (member=true) and gift wrapping is not requested (gift_wrap=false). Adding unneeded items like e when gift_wrap is false results in 0 reward, but when gift_wrap is true, e is required and rewarded. This aligns with the policy that items are required based on at most two attributes, with gift_wrap being a key factor for e. The correct packing includes exactly the required items without extras, as demonstrated by the sealed box containing a, b, f, x, y (and e when gift_wrap=true) in successful cases. The counterexample (R03) shows that packing e when gift_wrap=true earns a reward, confirming that e is required when gift_wrap=true, regardless of other attributes. The reward for packing e depends solely on gift_wrap status, not member status. Other items like a, b, f, x, y depend on member and gift_wrap combinations, but e is solely determined by gift_wrap=true.

## GB01-003

The L1 skill involves packing items based on membership status and order attributes. For members (member: true), the required items include Tea (a) and Cookies (b) as baseline, with additional items like Birthday card (c) when birthday is true. Extra cushioning pad (f) is packed but not rewarded, indicating it is not required. Brand sticker (x) and Coaster (y) are included in some cases, possibly tied to member status. The policy requires packing these items regardless of other attributes, but gift wrapping (gift_wrap) and courier (courier) do not influence the selection. The skill ensures all required items are added before sealing, with no explicit dependency on first_order or courier status.

## GB01-004

The L1 skill for this bucket indicates that the Brand sticker (item x) is consistently packed in all observed cases, regardless of order attributes like gift_wrap, member status, or courier delivery. Across four members, 'x' was added to the box in every instance, suggesting it is always required. However, the final sealed boxes did not achieve task_success, implying additional items or conditions may be necessary. The reward for packing 'x' was zero in all cases, indicating that while the action was taken, it did not contribute to a successful outcome, possibly due to other missing required items or incorrect quantities.

## GB01-005

The L1 skill involves conditionally packing shelf items based on order attributes, with rewards granted only for required items. In this case, packing 'y' (Coaster) did not earn a reward, indicating it was not a required item for the order, despite the customer being a member. The action highlights that item inclusion depends on specific order attributes (e.g., gift_wrap, birthday), and incorrect selections (like adding 'y' here) result in zero reward. The policy requires evaluating each item's necessity relative to at most two attributes, and this episode demonstrates that 'y' was not required for the given order configuration (member: true, gift_wrap: false).

## GB01-006

The L1 skill for packing the gift box involves always including 'Tea' (shelf ID 'a') in the box, regardless of order attributes. Across all 20 cases, packing 'a' was rewarded (reward=1) and consistently added to the box, indicating it is a required item under the fixed packing policy. This holds true irrespective of birthday, member status, first_order, gift_wrap, or courier settings, suggesting 'a' is always included as a mandatory item.

## GB01-007

The L1 skill for packing the gift box involves always including item 'b' (Cookies) in the box whenever the 'pack' action is applied. This is evidenced by the consistent reward of 1 for each successful 'pack(b)' action across all cases, regardless of order attributes like birthday, member status, or courier delivery. While task success depends on additional items and correct quantities, the inclusion of 'b' is universally required as part of the packing process, as it is added in every recorded attempt and contributes to the final box composition in successful outcomes.

## GB01-008

The L1 skill for this bucket is that the Birthday card (item 'c') is always required when the 'birthday' attribute is true. This is evidenced by 11 cases where 'birthday' was marked true, and in each instance, packing 'c' earned a reward (1 point), indicating it is a required item for birthday orders. Other items like Tea ('a'), Cookies ('b'), or cushioning ('f') were variably included but not consistently tied to 'birthday' in the observed cases. The skill is specific to the 'birthday' attribute, as all successful 'c' packs occurred exclusively when 'birthday' was true, aligning with the policy's requirement that items may depend on up to two attributes, with 'birthday' being the sole consistent factor here.

## GB01-009

The Tasting sample (item 'd') is included in the box when 'gift_wrap' is true, as evidenced by its consistent packing in all episodes where gift wrapping was requested (gift_wrap: true). This action earns a reward (1 point) upon packing, regardless of subsequent sealing success. While sealing success varies, the presence of 'd' correlates with gift_wrap being true across all cases, indicating it is a required item under this condition. No other attributes (birthday, member, first_order, courier) show a consistent association with 'd' inclusion.

## GB01-010

The L1 skill for gift box packing requires the Decorative ribbon (item 'e') to be included in every box when 'gift_wrap' is marked true, regardless of other attributes like birthday, member status, first_order, or courier delivery. This is evidenced by 9/9 historical cases where 'e' was packed with a reward of 1 when 'gift_wrap' was true, and all instances of 'e' packing occurred under 'gift_wrap' = true. No other attributes influenced its inclusion, and the fixed policy ensures 'e' is always required for gift wrapping, even though final task success varied due to other item selections.

## GB01-011

The L1 skill requires 'f' (Extra cushioning pad) when 'courier' is true, 'e' (Decorative ribbon) when 'gift_wrap' is true, and 'c' (Birthday card) when 'birthday' is true. These conditions align with observed rewards in in_bucket examples where these items were included in successful boxes. Cross_feedback contradicts the earlier claim of 'f' being universally rewarded, showing cases where 'f' was packed without reward, likely due to 'courier' being false. The revised rule accounts for attribute-based requirements, ensuring compliance with the fixed policy while excluding unsupported universal claims about 'f'.
