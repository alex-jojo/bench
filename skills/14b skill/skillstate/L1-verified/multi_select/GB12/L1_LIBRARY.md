# L1 Skill Library

## GB12-001

The L1 skill identifies that 'c' (Birthday card) is included when 'birthday' is true, and 'f' (Extra cushioning pad) is added for 'courier' deliveries. However, 'e' (Decorative ribbon) and other items like 'd' (Tasting sample) or 'y' (Coaster) are inconsistently included without clear attribute dependencies. The observed rewards for 'e' are 1 in some cases, but the policy does not explicitly link 'e' to any specific order attributes, leaving its inclusion uncertain. Task success depends on including required items based on attributes like 'birthday' and 'courier', but the exact rules for other items remain ambiguous due to insufficient successful examples. The lack of explicit conditions for 'e' and other items, combined with uncertain outcomes, suggests that the policy may involve additional, unobserved factors or combinations of attributes not captured in the provided data.

## GB12-002

In the given scenario, packing the Brand sticker (item 'x') under the conditions of a first-time order (first_order: true), non-member (member: false), no gift wrap (gift_wrap: false), and no courier delivery (courier: false) resulted in zero reward, indicating that 'x' was not a required item for this order. The box, after adding 'x', contained ['d', 'a', 'b', 'x'], but sealing it failed (task_success: false), suggesting that the required items were not fully met. The policy implies that items like 'a' (Tea), 'b' (Cookies), and 'd' (Tasting sample) were included, but 'x' was unnecessary here. This aligns with the observation that the reward for packing 'x' was 0, and the final sealed box did not meet the task's success criteria.

## GB12-003

The L1 skill involves recognizing that adding the Coaster (item 'y') does not contribute to task success, as it is not a required item under the given order conditions. Task success requires including items based on attributes like birthday (Birthday card 'c'), gift_wrap (Decorative ribbon 'e'), and courier (Extra cushioning pad 'f'). Missing any of these required items, even if others are present, leads to failure. The skill emphasizes verifying order attributes to determine required items and ensuring their inclusion in the box before sealing, as evidenced by cases where 'y' was added but task success remained false despite other items being present.

## GB12-004

The L1 skill involves identifying that item 'a' (Tea) is required in all successful packing scenarios, while other items like 'd' (Tasting sample), 'e' (Decorative ribbon), 'b' (Cookies), and 'c' (Birthday card) are conditionally included based on attributes such as gift_wrap (requiring 'e' and 'd'), birthday (requiring 'c'), first_order (requiring 'b' and 'd'), and member status (requiring 'e' and 'd'). Successful outcomes consistently include 'a' and additional items tied to specific order attributes, with 'e' and 'd' frequently appearing in gift-wrapped orders, 'c' in birthday orders, and 'b' in first-time or member purchases.

## GB12-005

The immediate reward for packing item 'b' (Cookies) is consistently 1 across all provided examples, regardless of order attributes like first_order or gift_wrap. Historical data shows no cases where 'b' was excluded from reward, even when conditions like first_order and gift_wrap were false. This suggests that 'b' is universally required under the store's policy, making the reward predictable as 1 whenever 'b' is packed. The earlier inconsistencies were likely misinterpretations of the policy, as all observed actions align with reward 1 for 'b'. No exceptions are evident in the dataset.

## GB12-006

The L1 skill involves recognizing that packing the Birthday card (item 'c') is required when the order's 'birthday' attribute is true, as evidenced by five cases where it earned a reward. Success depends on including additional items based on conditions: when 'gift_wrap' is true, items like decorative ribbon ('e') or extra cushioning ('f') may be needed, as seen in successful cases R06, R13, R15, and R17. However, the exact combination varies, with no single pattern, and sealing succeeds only when all required items are present, as shown in task_success outcomes. The presence of other items like 'a' (Tea) or 'b' (Cookies) appears context-dependent, with no clear necessity unless tied to specific attributes like 'member' status or 'courier' delivery.

## GB12-007

The L1 skill for this bucket is to recognize that the Tasting sample (item 'd') is required when the customer is a first-time buyer (first_order: true) or when gift wrapping is requested (gift_wrap: true). This is evidenced by cases where 'd' was packed and rewarded, particularly in scenarios involving first-time orders or gift-wrapped deliveries, even though other attributes like member status or courier preference varied. Successful task completion often included 'd' alongside other items like Tea (a), Cookies (b), and Decorative ribbon (e), suggesting that 'd' is a key component under these conditions, though the exact combination of required items depends on additional factors not fully captured by the observed attributes.

## GB12-008

Packing the Decorative ribbon (item 'e') is required when the order specifies Gift wrapping (gift_wrap is true). This is consistently rewarded across all cases where 'e' was packed, regardless of other attributes like birthday, member status, or first_order. The presence of gift_wrap as true is the sole determining factor for including 'e' in the box, as evidenced by the 1 reward given each time 'e' was added under this condition.

## GB12-009

The immediate reward for packing 'Extra cushioning pad' (item 'f') is consistently 1 when 'courier' is true, as all observed cases with this action had courier delivery enabled. This suggests the policy rewards 'f' specifically for courier orders, regardless of other attributes like 'birthday' or 'gift_wrap'. The condition is validated by the 4 consistent cases where 'courier' was true and the expected reward was 1, while the 6 unknowns may involve incomplete data or other untested scenarios. No contradictions exist, supporting the rule that 'f' earns a reward of 1 if 'courier' is true.
