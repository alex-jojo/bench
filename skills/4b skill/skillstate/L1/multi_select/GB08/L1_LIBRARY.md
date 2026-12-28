# L1 Skill Library

## GB08-001

The L1 skill determines which shelf items are required for packing based on the order's attributes. For a first_order with birthday false, member false, and gift_wrap false, the required items are Tea (a), Cookies (b), Brand sticker (x), Coaster (y), and Tasting sample (d). The Birthday card (c) is not required here, as the 'birthday' attribute is false. The policy mandates that the box must contain exactly one unit of each required item, with no extras. The example shows that adding 'c' (Birthday card) resulted in a reward of 0, indicating it was an unneeded item. The sealing is only valid when the box contains the exact required items, as seen in the case where the final box after sealing included 'c' but task_success was false, highlighting the importance of adhering to the required item set.

## GB08-002

The Tasting sample (item 'd') is always packed, as it was included in all four observed cases regardless of the order's attributes, including birthday, courier, and first_order status. This pattern holds across all four members, with 'd' consistently added to the box during the packing phase, irrespective of the specific combination of order attributes.

## GB08-003

The ribbon (e) is required when the order has a member (true) or birthday (true). The birthday card (c) is required only when both member and birthday are true. The brand sticker (x) is required when member is true. The Tasting sample (d) is required when birthday is true. The extra cushioning pad (f) is always included, likely due to first_order or gift_wrap attributes, but its inclusion is not strictly tied to the observed conditions. Tea (a), cookies (b), and coaster (y) are consistently packed, possibly as default items regardless of specific attributes. Sealing occurs only when all required items are packed once, with no extras, and the box contains exactly the required items.

## GB08-004

The 'f' item (Extra cushioning pad) is required when the customer is a member (member: true) or the order is for a birthday (birthday: true). This is based on observed cases where 'f' was packed in scenarios with member true or birthday true, aligning with the policy that items are required according to at most two attributes. In R03, member true; in R05, birthday true; and in R11, member true, all cases where 'f' was added, confirming the conditional dependency on these attributes.

## GB08-005

The fixed packing policy requires the inclusion of 'Tea' (a), 'Cookies' (b), and 'Brand sticker' (x) in every box. Additional items are packed based on the order's attributes: 'Birthday card' (c) is included when the order has a birthday occasion (birthday: true), 'Extra cushioning pad' (f) is added for first-time customers (first_order: true), 'Decorative ribbon' (e) is included if gift wrapping is requested (gift_wrap: true), 'Tasting sample' (d) is added for courier delivery (courier: true), and 'Coaster' (y) is included for store members (member: true). Items not tied to specific attributes are not packed, ensuring the box contains exactly the required items without extras.

## GB08-006

The 'y' item (Coaster) is always packed in the gift box, regardless of the order attributes, as per the fixed packing policy. This is evidenced by its inclusion in all four historical cases (R03, R05, R07, R08), where it was added via the 'pack' action despite varying order conditions. However, the feedback for these actions was 0, indicating that the Coaster was not required in any of the cases, yet it was still packed. The policy mandates that the box must contain exactly one unit of every required item, and the inclusion of 'y' in all cases suggests a consistent, though unexplained, requirement. The decision to pack 'y' aligns with the fixed policy, even when it does not correspond to any of the five attributes (birthday, member, first_order, gift_wrap, courier).

## GB08-007

The analysis of the task reveals that the item 'a' (Tea) is consistently packed in all cases, indicating it is always required. 'b' (Cookies) is also universally included, suggesting it is always required. The item 'c' (Birthday card) is present when the order has a 'birthday' attribute set to true. 'd' (Tasting sample) is included when the 'courier' attribute is true. 'e' (Decorative ribbon) is added when both 'birthday' and 'member' attributes are true. 'f' (Extra cushioning pad) is required when 'gift_wrap' is true. 'x' (Brand sticker) is present when 'member' is true. 'y' (Coaster) is included when 'first_order' is true. These patterns align with the observed condition_statistics and case records, where each item's inclusion is tied to specific order attributes, ensuring the box contains exactly one unit of every required item and no others.

## GB08-008

The 'Cookies' (item 'b') is always packed in all cases, as it is included in every recorded action where it was added to the box. This is supported by the condition_statistics, which show that 'b' was packed in all 20 cases across varying order attributes. The reward of 1 for each 'pack(b)' action confirms its consistent inclusion, regardless of the order's birthday, member status, first_order, gift_wrap, or courier attributes. The policy requires evaluating each shelf item based on the order's attributes, but 'b' is universally required, as evidenced by its presence in every successful packing step across all member records.

## GB08-009

The L1 skill involves packing the 'Birthday card' (item c) when the order specifies a birthday occasion, as evidenced by the consistent inclusion of 'c' in all successful cases. The policy requires that 'c' is always packed when 'birthday' is true, which is true in all three cases. Other items are packed based on attributes like 'gift_wrap' and 'courier', but the critical requirement is the inclusion of 'c' to satisfy the task. The successful outcomes confirm that 'c' is a required item, while other items are added conditionally based on the order's attributes, though not always.

## GB08-010

The packing of items depends on the order's attributes, with specific items required based on the following conditions: 'c' (Birthday card) is required when 'birthday' is true, 'd' (Tasting sample) is required when 'gift_wrap' is true, and 'e' (Decorative ribbon) is required when 'birthday' is true. 'a' (Tea) and 'b' (Cookies) are consistently included in all cases, while 'f' (Extra cushioning pad) is added in some scenarios. The 'member' status is always true, but no specific item is tied to it. The 'courier' attribute does not directly dictate item inclusion, as 'd' is packed in both true and false cases. Items are packed according to these rules, with the final seal requiring exactly one unit of each required item and no extras.

## GB08-011

The 'Decorative ribbon' (item e) is always required when 'Gift wrapping' is marked Yes (gift_wrap = true), which is consistently true across all recorded cases. This is evidenced by its inclusion in every successful packing step where gift_wrap was active, regardless of other attributes like birthday, member status, or first_order. The policy confirms that e is always required under the fixed packing rule when gift_wrap is true, as no cases show e being omitted when gift_wrap was marked Yes.

## GB08-012

The 'Extra cushioning pad' (item 'f') is always required in the packing process, as evidenced by its consistent inclusion in all successful attempts across varying order attributes. This item is packed in every case, regardless of whether the order includes a birthday occasion, member status, first_order, gift_wrap, or courier delivery. The fixed packing policy mandates the inclusion of 'f' in all scenarios, as it is the only item consistently added in step 2 or 3 with a reward of 1, even when other items like 'a', 'b', or 'd' are present. Its requirement is not tied to any specific attribute but is universally mandated by the store's policy.
