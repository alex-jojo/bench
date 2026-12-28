# L1 Skill Library

## GB06-001

The skill dictates that the 'Birthday card' (item 'c') is required only when the order's 'birthday' attribute is true. Other items are packed based on the order's 'member' status (e.g., members may receive additional items) and 'courier' delivery (e.g., courier orders require a 'Brand sticker' (x) for packaging). However, historical records show that 'c' was packed in cases where 'birthday' was false, leading to task failure, indicating that 'c' is not universally required. The correct approach is to pack 'c' only when 'birthday' is true, and other items based on specific attributes, ensuring the final box contains exactly one unit of each required item without extra copies or unneeded items.

## GB06-002

The task requires packing exactly the items specified by the order's attributes. For the given order (birthday: false, member: false, first_order: false, gift_wrap: false, courier: true), the required items are determined by the fixed packing policy. The 'Tasting sample' (d) was packed in an attempt but earned 0 reward, indicating it is not required. The final seal must contain only the necessary items, as seen in the case outcome where sealing with items b, x, c, d, e, a resulted in task_success: false. This suggests that the correct packing depends on the order's attributes, and any extra items or incorrect quantities lead to failure. The policy mandates that the box must include exactly one unit of every required item, with no extras, to succeed.

## GB06-003

The 'e' item (Decorative ribbon) is always required, as evidenced by its inclusion in all three cases (R11, R15, R18) regardless of order attributes. In each case, 'e' was added to the box, with no variation in the attributes (birthday: false, courier: true/false, member: true/false). This suggests the item is always required, irrespective of the five attributes, based on the fixed packing policy. The policy dictates that each shelf item is evaluated for inclusion based on up to two attributes, but 'e' is consistently packed, indicating it is always required.

## GB06-004

The gift box must include a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad). If courier delivery is true, add y (Coaster); if courier delivery is false, add x (Brand sticker). This is based on the observed patterns in the cases where courier status determines the inclusion of either the coaster or the brand sticker, while other items are consistently required regardless of attributes.

## GB06-005

The Brand sticker (x) is required when the customer is a member (member: true) or the delivery is courier (courier: true). The birthday card (c) is required when the order is for a birthday (birthday: true). Other items are packed based on the presence of these attributes, but the exact requirements are not consistently determined in the examples, leading to task_success being false in some cases.

## GB06-006

Pack the Coaster (y) and Ribbon (e) always. Include Tea (a) and Cookies (b) in all cases. Add Birthday card (c) if the order is a birthday. Include Tasting sample (d) when gift wrapping is requested. Provide Extra cushioning pad (f) for first-time customers. Ensure the box contains exactly one unit of each required item and no others before sealing.

## GB06-007

The 'a' (Tea) item is always packed in every case, as evidenced by its consistent inclusion in all successful sealing actions. Other items are packed based on order attributes: 'c' (Birthday card) is included when 'birthday' is true, 'x' (Brand sticker) and 'y' (Coaster) are added when 'member' is true, and 'e' (Decorative ribbon) is included when 'gift_wrap' is true. The sealing succeeds only when the box contains exactly one unit of every required item, with 'a' always present as a mandatory component. The policy ensures that each shelf item is packed once if required by the order's attributes, and 'a' is universally required across all cases.

## GB06-008

The skill involves always packing item 'b' (Cookies) regardless of order attributes, as evidenced by its consistent inclusion in successful cases. Other items are determined by the order's attributes: 'c' (Birthday card) when birthday is true, 'e' (Decorative ribbon) or 'f' (Extra cushioning pad) when gift_wrap is true, and 'x' (Brand sticker) when member is true. 'b' is always required, while other items are conditionally added based on the five attributes defined in the policy.

## GB06-009

The Birthday card (item c) is packed when the order's 'birthday' attribute is true. This is confirmed across all 5 cases where the item was added, which consistently had 'birthday': true. The policy requires packing item c in scenarios where the birthday occasion is marked Yes, regardless of other attributes like courier, gift_wrap, or member status. The decision is based solely on the 'birthday' attribute, as evidenced by the consistent inclusion of item c in all cases where birthday was true, and exclusion when it was false (though no such cases are recorded in the dataset).

## GB06-010

The 'Tasting sample' (item 'd') is always required in the gift box, as evidenced by its consistent inclusion in all successful packing actions across the recorded cases. The policy dictates that 'd' is packed regardless of the order's attributes, as it is added in every scenario where the action was executed, and its inclusion is rewarded (1 point) in all cases. Other items vary based on the order's attributes, but 'd' is universally required.

## GB06-011

The 'Decorative ribbon' (item 'e') is consistently required in all successful cases, as it is always packed and included in the final sealed box. Other items are packed based on the order's attributes, with 'e' being a fixed requirement. The packing policy ensures that 'e' is included regardless of specific order attributes, while other items may vary depending on conditions like 'birthday' or 'gift_wrap'. The final sealed box must contain exactly one unit of every required item, with 'e' always present in successful outcomes.

## GB06-012

The 'f' (Extra cushioning pad) is always packed due to 'gift_wrap' being true in all cases, as evidenced by its consistent inclusion across all member records. Other items like 'a' (Tea), 'b' (Cookies), 'e' (Decorative ribbon), and 'd' (Tasting sample) are packed based on attributes like 'birthday' (when true) and 'courier' (always true), while 'c' (Birthday card) is only included when 'birthday' is true. The 'pack(f)' action is required in every scenario, and 'seal()' is called only when the box contains exactly one unit of each required item, as verified by the task_success outcomes in cases R06, R07, R09, and R06.
