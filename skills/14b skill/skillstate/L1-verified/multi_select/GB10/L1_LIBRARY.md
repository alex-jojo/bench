# L1 Skill Library

## GB10-001

The L1 skill involves accurately determining which items are required based on the order's attributes (birthday, member, first_order, gift_wrap, courier) and packing exactly those items without adding extras. In the provided cases, packing the Birthday card (item 'c') was attempted, but task success was not achieved, indicating that other required items may have been missing or unnecessary items were included. The skill requires applying the fixed packing policy to include only items mandated by the order's specific attributes, ensuring the sealed box contains exactly one unit of each required item and no others.

## GB10-002

Packing item d (Tasting sample) contributes to task success when gift_wrap is True, as evidenced by 8 counterexamples where it earned a reward of 1 under varying conditions including gift_wrap=True, first_order=True, or birthday=True. However, in 2 cases with gift_wrap=False and birthday=True, packing d earned 0, indicating it is not required under those specific conditions. The policy appears to require item d only when gift_wrap is True, but this remains uncertain due to conflicting evidence when gift_wrap=False but d was still rewarded in some scenarios.

## GB10-003

The Decorative ribbon (item 'e') is required when 'gift_wrap' is true, as evidenced by counterexamples where packing 'e' earned a reward of 1 under gift_wrap: true. In the original case with gift_wrap: false, packing 'e' earned 0, confirming it is not required without gift_wrap. Other attributes like 'birthday' or 'member' do not independently trigger 'e' inclusion. The policy links 'e' directly to the 'gift_wrap' attribute, making it conditionally required based on that single factor.

## GB10-004

When first_order is true and member status varies, the packing policy requires specific items based on order attributes. However, in observed cases, items like 'c' (Birthday card) were included despite birthday being false, indicating a possible error. The reward for packing 'f' (Extra cushioning pad) was zero, suggesting it's not required under these conditions. Task failure occurred due to missing required items or incorrect inclusions, highlighting the need to strictly adhere to attribute-based item selection rules.

## GB10-005

In the observed cases, packing 'x' (Brand sticker) was attempted but earned no reward, suggesting it may not be a required item under the current policy. Both cases involved first-time orders (first_order: true) and non-member customers, yet the boxes included 'c' (Birthday card) in R07 (birthday: true) but not 'e' (Decorative ribbon) despite gift_wrap: true. The inclusion of 'f' (Extra cushioning pad) and 'a'/'b' (Tea/Cookies) appears consistent across cases, though task_success remained false, indicating incomplete fulfillment of required items. The presence of 'y' (Coaster) in R20 (gift_wrap: false) suggests it may not be tied to gift wrapping. The policy likely requires specific item combinations based on order attributes, but the exact conditions remain unclear from this data.

## GB10-006

Packing the Coaster (item 'y') is never required under the fixed policy, as evidenced by five cases where it was added to the box but all resulted in task failure. Across these episodes, 'y' was included in boxes with varying order attributes (e.g., birthday, gift_wrap, courier) and other items, yet none achieved success, indicating that 'y' is not conditionally required by any of the five attributes (birthday, member, first_order, gift_wrap, courier). The reward for packing 'y' was consistently 0, confirming it is not a mandated item. Successful boxes in the records excluded 'y', suggesting its presence violates the packing policy.

## GB10-007

The immediate reward for packing an item is 1 only if it is the first successful inclusion of a required item, determined by observed patterns in successful cases. Historical data shows that when gift_wrap is true, items like Tea (a) are frequently included, but not strictly required. However, in cases where gift_wrap is true and the order includes other attributes (e.g., birthday, first_order), 'a' is sometimes required. The reward is 1 if 'a' is required based on gift_wrap being true and it is the first pack of that item. If gift_wrap is false, 'a' is not required, so the reward is 0. Exceptions exist, but this rule aligns with most observed patterns where 'a' was expected to yield a reward when gift_wrap was true.

## GB10-008

The L1 skill involves recognizing that item 'b' (Cookies) is consistently required in the packing process, as evidenced by the repeated successful pack actions with a reward of 1 across diverse order attributes. Historical records show that whenever 'b' was packed, it was rewarded, indicating it is a mandatory item regardless of conditions like gift_wrap, birthday, or first_order. Successful task completion often included 'b' alongside 'a' (Tea) and 'f' (Extra cushioning pad), suggesting these form a core set, though additional items may vary. The skill emphasizes prioritizing 'b' early to secure the reward and align with the fixed packing policy.

## GB10-009

When the order indicates a birthday (birthday: true) and gift wrapping is requested (gift_wrap: true), the Birthday card (item c) must be included in the gift box. This is supported by 5 consistent cases where packing item c earned 1 reward under these conditions, while the counterexample (profile-01) shows that when gift_wrap is false, item c is not required even if birthday is true. The reward for packing item c is 1 only when both conditions are met; otherwise, it is 0.

## GB10-010

The L1 skill identifies that item 'd' (Tasting sample) is required when gift_wrap is true or when both 'a' (Tea) and 'b' (Cookies) are present in the box. Counterexamples (profile-01, profile-21) confirm 'd' is unneeded without gift_wrap and without both 'a'/'b'. However, profile-23 shows a contradiction: expected reward 1 for packing 'd' when neither condition was met, but actual reward was 0, suggesting the rule holds. Uncertainty remains for cases where 'a'/'b' are present without gift_wrap, as no such examples are fully resolved in the data.

## GB10-011

The Decorative ribbon (item 'e') is required and earns a reward of 1 when gift wrapping is requested (gift_wrap: true), as seen in all in_bucket examples where 'e' was packed under true gift_wrap conditions. The cross_feedback example with gift_wrap: false shows no reward for packing 'e', confirming this condition. Other items like 'c' (Birthday card) and 'a' (Tea) are conditionally included based on birthday and first_order attributes, but these are not directly tested in the provided evidence. The policy mandates exact inclusion of required items once, with sealing only after all are added, as reflected in task_success outcomes.

## GB10-012

The L1 skill for packing 'Extra cushioning pad' (item 'f') is to include it in the box whenever 'Gift wrapping' is requested (gift_wrap is true), as evidenced by the consistent reward of 1 for the first successful pack of 'f' across multiple cases. This aligns with the policy that 'f' is required under gift_wrap conditions, though task success also depends on other items and attributes.
