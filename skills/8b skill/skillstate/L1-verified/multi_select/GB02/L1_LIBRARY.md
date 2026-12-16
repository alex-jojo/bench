# L1 Skill Library

## GB02-001

The L1 skill involves packing item 'c' (Birthday card) in all observed cases, but this action does not contribute to task success as it earns zero reward. The correct required items depend on order attributes, with 'c' being included in final boxes despite its lack of reward, indicating it is not a mandatory component. The policy requires items based on at most two attributes, but the exact mapping remains unclear from the data, as task_success is consistently false across all case outcomes, suggesting discrepancies between packed items and required items.

## GB02-002

The Tasting sample (item 'd') is included in the box when gift_wrap is true, and it may also be included in cases where other attributes like birthday or first_order are true. This is supported by reward 1 in profile-14 (gift_wrap true) and counterexamples like profile-22 (gift_wrap false, first_order true) and profile-23 (gift_wrap false, birthday true). However, the exact combination of conditions remains uncertain due to inconsistent rewards in similar scenarios (e.g., profile-11: gift_wrap true but reward 0). The reward depends on whether the inclusion aligns with the required conditions, but the full dependency structure is not definitively established.

## GB02-003

In the task of packing a gift box, the L1 skill involves selecting items based on order attributes like birthday, gift_wrap, and member status. In the observed case (GB02-003), packing the 'Extra cushioning pad' (item 'f') resulted in a zero reward, indicating it was not a required item. The final box included 'e' (Decorative ribbon), 'a' (Tea), 'b' (Cookies), and 'f', but the task failed (task_success: false), suggesting the required items were not fully met. The policy requires items to be determined by at most two attributes, and the inclusion of 'f' (unrelated to the birthday or gift_wrap attributes) likely caused the failure. The correct items should align with attributes like 'birthday' (true) and 'gift_wrap' (true), which might necessitate 'c' (Birthday card) and 'e' (Decorative ribbon), but the observed box lacked 'c' and included 'f' erroneously. This highlights the need to strictly adhere to attribute-driven item selection and avoid adding non-required items.

## GB02-004

The L1 skill for packing and sealing the gift box involves selecting items based on order attributes, with 'Brand sticker (x)' consistently packed in historical attempts but not rewarded, indicating it may not be required. Successful packing requires including items like 'Tea (a)', 'Cookies (b)', and 'Decorative ribbon (e)' when 'gift_wrap' is true, while 'Birthday card (c)' is omitted in cases where 'birthday' is true, suggesting attribute-specific dependencies. The policy prioritizes items like 'Extra cushioning pad (f)' and 'Coaster (y)' based on 'member' and 'courier' statuses, but the exact rules remain ambiguous due to incomplete task_success in all recorded episodes.

## GB02-005

Packing item 'y' (Coaster) is not required under any observed conditions. In all three cases (R10, R12, R15), packing 'y' resulted in a reward of 0, indicating it is not a required item. The final sealed boxes included other items like 'a' (Tea), 'b' (Cookies), 'f' (Extra cushioning pad), or 'x' (Brand sticker) instead, suggesting that 'y' is never part of the required packing list. This aligns with the policy that items are required based on at most two attributes, and 'y' does not appear to meet any such criteria in the observed scenarios.

## GB02-006

Item 'a' (Tea) is always packed when 'gift_wrap' is marked true, and additionally required when the customer is a store member. It is never required when 'gift_wrap' is false, and its inclusion is contingent on the 'gift_wrap' attribute being true across all observed cases.

## GB02-007

The L1 skill for this bucket involves always including item 'b' (Cookies) in the box, as it is rewarded in every action. Additional items are conditionally required based on order attributes: 'e' (Decorative ribbon) when gift_wrap is true, 'c' (Birthday card) when birthday is true, 'a' (Tea) as a default, 'f' (Extra cushioning pad) when courier is true, and 'x' (Brand sticker) when member is true. These patterns are derived from observed successful and failed outcomes across 20 cases, where the correct combination of items aligns with the task's fixed policy. The reward for packing 'b' consistently indicates its necessity, while other items vary based on attribute interactions. Successful sealing requires exactly one unit of each required item and no extras, as evidenced by the final box contents in successful episodes.

## GB02-008

The L1 skill involves always packing the Birthday card (item 'c') when the order specifies a birthday occasion (birthday: true), regardless of other attributes like gift_wrap, courier, or first_order. This action consistently earns a reward of 1 in all recorded cases where birthday is true, indicating it is a required item for birthday orders. Other items (e.g., Tea, Cookies, Decorative ribbon) may vary based on additional conditions, but 'c' is universally mandated for birthday occasions.

## GB02-009

The Tasting sample (item 'd') is always required in the gift box, regardless of the order attributes. This is evidenced by its inclusion in all four recorded cases (R04, R11, R13, R14) where it was packed and remained in the final box. While other items like 'a', 'b', 'c', 'e', or 'f' may vary based on attributes like gift_wrap or courier, 'd' is consistently added as part of the packing process. The reward for packing 'd' was 1 in all instances, confirming its necessity. However, task success in some cases (e.g., R13) depended on avoiding additional items like 'f', indicating that 'd' itself is always required, but other items may be conditionally included or excluded.

## GB02-010

The Decorative ribbon (item 'e') is always included when gift wrapping is requested (gift_wrap: true), as evidenced by 11 successful pack actions across all cases where this attribute was set to true. This pattern holds regardless of other order attributes like birthday, member status, or courier selection, indicating a direct dependency on the gift_wrap flag. The fixed policy requires 'e' to be added to the box whenever the 'Gift wrapping' option is marked Yes on the order slip.

## GB02-011

The 'Extra cushioning pad' (item 'f') is always required when the order specifies courier delivery, as evidenced by its consistent inclusion in all recorded successful attempts where 'courier' is true. This item is packed in every case with courier delivery, earning a reward, and is included in the final sealed box regardless of other attributes. The policy mandates 'f' as a mandatory item for courier orders, ensuring it is added in all such cases. No counterexamples exist in the data, and the reward for packing 'f' is consistently 1 when courier is true. The cross_feedback example, where 'courier' was false and packing 'f' yielded no reward, does not contradict this rule and aligns with it, as 'f' is only required when courier is true.
