# L1 Skill Library

## GB05-001

When packing items for a member (order.member=true), the Birthday card (item c) is not rewarded (feedback.reward=0) if the order's birthday attribute is false, regardless of other factors like first_order or gift_wrap. This indicates that item c is only required when birthday is true. Additionally, sealing the box without including all required items based on the order's attributes (e.g., gift_wrap, courier) results in task failure (task_success=false), even if the box contains some items. The examples show that packing item c alone does not fulfill the required item set, and the correct items depend on the specific order attributes, which vary across cases.

## GB05-002

The L1 skill identifies that packing item 'd' (Tasting sample) is not required under any of the five attributes (birthday, member, first_order, gift_wrap, courier), as evidenced by zero reward in all three cases where it was packed. The failed task outcomes indicate that the boxes contained unnecessary items like 'd' alongside other items (e.g., 'x', 'f', 'a', 'b', 'y', 'c', 'e'), violating the policy of including exactly one unit of every required item. Required items appear to depend on specific attribute combinations: 'c' (Birthday card) for birthday orders, 'e' (Decorative ribbon) for gift_wrap, 'x' (Brand sticker) for members, and 'f' (Extra cushioning pad) for courier deliveries. However, the observed cases lacked consistent inclusion of these required items, leading to task failure despite correct packing of some attributes.

## GB05-003

In two cases where the customer was a store member (member: true), first_order: false, gift_wrap: false, and birthday: false, the pack action on item 'e' (Decorative ribbon) was attempted but did not contribute to task success. Both episodes started with an empty box and 12 calls left, but the final boxes included additional items (e.g., 'y' [Coaster] in one case, 'd' [Tasting sample] in another) that were not required under the observed conditions. The reward for packing 'e' was 0, indicating it was not a required item in the correct configuration. Task failure occurred despite correct packing of 'e', suggesting other items or conditions (e.g., courier delivery status, unobserved attributes) influenced the required set. The policy likely requires specific item combinations based on attributes not captured here, but the observed actions did not align with the correct solution.

## GB05-004

The L1 skill involves recognizing that packing items like 'f' (Extra cushioning pad) is not required under the given policy unless specific conditions are met, such as courier delivery. However, in this case, even with courier being true, adding 'f' did not contribute to task success, indicating that the policy may require items based on other attributes like gift_wrap or birthday, which were false here. The analysis shows that the initial order lacked conditions that would necessitate items like 'c' (Birthday card) or 'e' (Decorative ribbon), and the final box included unnecessary items (e.g., 'f') without meeting the criteria for required items, leading to a failed outcome despite correct packing actions.

## GB05-005

The Brand sticker (item x) is not required under any of the observed conditions, as its inclusion in the box did not contribute to task success and earned zero reward in all cases. The policy does not mandate its use based on attributes like membership, first order, or gift wrap status, and it was packed in both member and non-member scenarios without affecting the outcome. Correct required items likely depend on other unobserved factors or different attribute combinations not present in the provided records.

## GB05-006

The L1 skill identifies that the Coaster (item y) was added in all three cases regardless of varying order attributes (member status, first_order, gift_wrap, courier), but task success was consistently false. This suggests that item y is not conditionally required by the packing policy and its inclusion may be an error. The failure to seal successfully in all cases indicates missing or incorrect items in the box, unrelated to y's presence. The policy likely requires other items (e.g., decorative ribbon e in R01, brand sticker x in R03) based on attributes like gift_wrap or courier, which were absent despite being added in some cases. The skill emphasizes that item y's inclusion lacks a clear conditional link to order attributes and does not contribute to task success, while other required items may be missing based on the specific order context.

## GB05-007

Packing item 'a' (Tea) is consistently rewarded (1 point) whenever it is added to the box, regardless of order attributes. The success of the task depends on other items and conditions, but 'a' is a required item in scenarios where it is included in the final box, as evidenced by its presence in both successful and unsuccessful outcomes. The policy does not explicitly tie 'a' to specific attributes like birthday or gift_wrap, but its inclusion is always credited when performed.

## GB05-008

The L1 skill involves packing the item 'b' (Cookies) into the gift box, as it is consistently rewarded across all cases. However, successful task completion (task_success) depends on including additional items based on order attributes: 'c' (Birthday card) when birthday is true, 'e' (Decorative ribbon) when gift_wrap is true, and possibly 'x' or 'y' for members. The presence of 'b' alone does not guarantee success, but it is always required, while other items vary conditionally on the order's characteristics.

## GB05-009

The L1 skill identifies that the Birthday card (item 'c') is required whenever the order's 'birthday' attribute is true, which is consistently observed in all successful packing outcomes. This aligns with the policy that items are required based on attributes, and 'c' is always included in successful cases where 'birthday' is marked true. Other items like 'e' (Decorative ribbon) may be conditionally required (e.g., when 'gift_wrap' is true), but their presence varies across cases, suggesting they are not universally mandated. The skill emphasizes verifying 'c' as a core requirement for birthday orders and cross-checking other attributes to ensure all required items are included, as missing critical items (like 'e' in R16) leads to task failure despite correct inclusion of 'c'.

## GB05-010

The L1 skill involves recognizing that packing the Tasting sample (item 'd') is consistently rewarded when it is required by the order's gift_wrap attribute, which is true in 6 out of 10 cases. However, successful sealing depends on including all required items based on the order's attributes, such as including the Birthday card (item 'c') when birthday is true, Decorative ribbon (item 'e') when gift_wrap is true, and other items like Tea (item 'a') or Cookies (item 'b') in various combinations. The presence of items like Brand sticker (item 'x') or Coaster (item 'y') does not correlate with task success, indicating they are not required under the observed conditions. The skill requires identifying which items are mandated by the order's attributes (e.g., gift_wrap, birthday) and ensuring they are included in the box before sealing, while avoiding unneeded items.

## GB05-011

The L1 skill involves identifying and packing items based on the order's attributes (birthday, member, first_order, gift_wrap, courier) according to a fixed policy. Decorative ribbon (e) is required **only when gift_wrap is true**, earning 1 reward for its first-time inclusion in such cases and 0 otherwise. Counterexamples (e.g., profile-18, profile-02) confirm that packing e when gift_wrap is false results in 0 reward, aligning with the policy. Other items (e.g., birthday card c for birthday=true) follow similar attribute-specific rules, but e's inclusion is strictly tied to gift_wrap. Cases where e was packed when gift_wrap was true (e.g., R02, R04, R06) achieved success, while packing e when gift_wrap was false (e.g., R05, R18) led to zero rewards and failed task success due to unneeded items. The policy emphasizes precise alignment between gift_wrap and e's inclusion.

## GB05-012

The L1 skill involves recognizing that the 'Extra cushioning pad' (item 'f') is required whenever the order specifies gift wrapping, as evidenced by the reward given each time 'f' was packed in cases where 'gift_wrap' was true. This aligns with the policy that gift wrapping necessitates including cushioning, regardless of other attributes like membership, first order, or birthday status. Successful sealing in cases like R06 and R08 included 'f' alongside other condition-specific items, while failures (e.g., R05, R16) often involved missing or extra items beyond the required set.
