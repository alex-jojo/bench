# L1 Skill Library

## GB01-001

When courier delivery is true and other order attributes (birthday, member, first_order, gift_wrap) are false, the required items are 'b' (Cookies) and 'f' (Extra cushioning pad). Packing additional items like 'd' (Tasting sample) or 'a' (Tea) results in an incorrect final box, as seen in case R15 where sealing failed despite including these extras. The reward for packing 'd' was 0, confirming it was not required. Always verify order attributes to ensure only necessary items are packed, avoiding over-inclusion that leads to task failure.

## GB01-002

The Decorative ribbon (item 'e') is required when 'Gift wrapping' is true, regardless of other attributes. In the original scenario (gift_wrap: false), packing 'e' earned 0 reward, confirming it was unneeded. Counterexamples with gift_wrap: true show 'e' was required (reward: 1). Other attributes (birthday, member, courier) do not independently determine 'e's inclusion. Task success depends on including all required items under the order's specific conditions.

## GB01-003

The observed data indicates that item 'f' (Extra cushioning pad) is required only when 'courier' delivery is true, regardless of other attributes. In cases where 'courier' was false (e.g., R03, R19), packing 'f' earned 0 reward, confirming it was not required. Conversely, in counterexamples with 'courier' true (e.g., profile-18, profile-22), 'f' was rewarded 1, indicating it was required. Other attributes (member, first_order, gift_wrap, birthday) do not independently determine 'f's inclusion. The consistent pattern across all examples supports this rule, with no contradictions when 'courier' is the sole determining factor. The initial assumption that 'f' depends on other attributes was invalidated by cases where 'courier' alone dictated its requirement.

## GB01-004

Packing the 'Brand sticker' (item x) is consistently attempted in all cases, but it does not contribute to task success as it earns no reward. The required items depend on order attributes: 'Birthday card' (c) is needed when 'birthday' is true, 'Decorative ribbon' (e) or 'Extra cushioning pad' (f) may be required for gift wrapping, and 'Coaster' (y) or 'Tea' (a) appear in some boxes but are not universally necessary. Task success requires including all conditionally required items based on the order's attributes, which were not fully met in any of the recorded attempts.

## GB01-005

In the given scenario, packing the Coaster (item 'y') resulted in zero reward, indicating it wasn't a required item under the current order attributes (non-birthday, non-gift wrap, member, non-first order, non-courier). The action added 'y' to the box but didn't align with the packing policy's requirements, as evidenced by the failed task success despite including 'y' in the final sealed box. The condition_statistics confirm the order's attributes and initial state, showing no mandatory inclusion of 'y' based on the fixed policy.

## GB01-006

The L1 skill involves identifying required items based on order attributes: pack 'Tea' (a), 'Cookies' (b), and 'Extra cushioning pad' (f) always. Add 'Birthday card' (c) if the order is for a birthday, and 'Decorative ribbon' (e) if gift wrapping is requested. Avoid including other items like 'Coaster' (y) or 'Brand sticker' (x) as they are not required in successful cases. Check the order's 'birthday' and 'gift_wrap' flags to determine additional inclusions, ensuring the box contains exactly one unit of each required item without extras.

## GB01-007

The L1 skill involves recognizing that packing item 'b' (Cookies) is consistently rewarded when added to the box, indicating it's a required item under various order conditions. Success depends on including exactly the required items (like 'b') without extras, as seen in cases like R07 where task success was achieved with ['a', 'e', 'f', 'b'], while failures in cases like R03 occurred due to unnecessary items. The policy likely ties 'b' to scenarios involving gift wrapping or first-time purchases, though exact attribute dependencies require further analysis of order attributes across successful cases.

## GB01-008

The L1 skill identifies that packing the Birthday card (item 'c') is always required when the order's 'birthday' attribute is true, as evidenced by the consistent reward of 1 for its first pack across all 11 cases. This aligns with the policy that birthday orders necessitate the inclusion of a Birthday card. However, task success during sealing depends on including all required items, as seen in cases like R08 (success with items a, f, b, c) versus R04 (failure with items c, a, b). The data shows no other item is universally required, but conditional requirements (e.g., gift_wrap, courier) may influence additional items, though this bucket does not isolate those patterns. The skill emphasizes that item 'c' is a guaranteed requirement for birthday orders, while other items' inclusion depends on unobserved policy rules.

## GB01-009

Packing the Tasting sample (item d) is rewarded when it is included in the box, as observed in all cases where it was packed (R06, R11, R12, R13, R16). Successful task completion (task_success: true) correlates with including items like Tea (a), Cookies (b), and Decorative ribbon (e), along with d, especially when gift_wrap is true (R12, R13) or when combined with Birthday card (c) and other essentials (R16). However, the presence of d alone does not guarantee success, as seen in cases where additional items or conditions (e.g., courier delivery, birthday status) were also required.

## GB01-010

The L1 skill for this task involves identifying that the Decorative ribbon (item 'e') is required whenever the order specifies gift wrapping (gift_wrap: true), which is consistently rewarded in all cases where it was packed. Additionally, the Birthday card (item 'c') is included when the order is for a birthday (birthday: true), and Extra cushioning pad (item 'f') is added for courier deliveries (courier: true). Successful outcomes occur when all required items based on these attributes are included in the box, while failures result from missing these conditionally required items or including unnecessary ones like Brand stickers (item 'x') or Tasting samples (item 'd').

## GB01-011

The L1 skill involves recognizing that the item 'Extra cushioning pad' (f) is required only when courier delivery is true, as evidenced by consistent reward 1 in all observed cases with courier=true and reward 0 in counterexamples with courier=false. This aligns with the policy that 'f' is mandatory for courier shipments but not for pickup. Task success also depends on including other items like 'Birthday card' (c) when applicable, but 'f' alone is not sufficient for success. The revised rule clarifies that 'f' is conditionally required based on the courier attribute, not universally mandated.
