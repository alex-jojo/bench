# L1 Skill Library

## GB05-001

The skill's claim that 'Birthday card' (item 'c') is packed when 'member' is true is contradicted by multiple counterexamples where 'c' was packed when 'member' was false. However, 'c' is consistently packed when 'birthday' is true (e.g., profile-23, profile-17, profile-01). The policy allows items to depend on up to two attributes, and 'c' is directly linked to 'birthday' in these cases. 'Member' is not explicitly tied to 'c' in the policy, so the skill's rule is invalid. The correct condition for 'c' is that it is packed when 'birthday' is true, not 'member'.

## GB05-002

The Tasting sample (d) is not universally required. Evidence shows it is sometimes packed but excluded from the final box, and its inclusion is inconsistent across orders. While some instances reward packing 'd', the final boxes in those cases do not include it, indicating that the policy does not universally require it. The policy's conditions for 'd' remain unverified due to conflicting outcomes across different orders, leaving its applicability open.

## GB05-003

The 'Decorative ribbon' (item 'e') is conditionally required when 'Gift wrapping' is marked Yes, but not required for courier delivery. However, the policy allows for exceptions where 'e' may be packed even when 'gift_wrap' is No, leading to inconsistent rewards. The skill emphasizes that 'e' is required for 'gift_wrap' Yes, but the data shows that courier delivery (courier: true) does not exclude 'e' from being packed, resulting in conflicting outcomes. The policy mandates exactly one unit of every required item, but the data indicates that 'e' is sometimes included unnecessarily, leading to failed tasks. Thus, the skill must account for 'gift_wrap' as the primary condition for 'e', while acknowledging that courier delivery does not strictly prohibit its inclusion, despite policy contradictions in some cases.

## GB05-004

The L1 skill for the bucket involves packing items based on the order's attributes. When courier delivery is true (as in this case), the required items are determined by the policy, which evaluates each shelf item against up to two attributes. The observed case shows that packing 'f' (Extra cushioning pad) was done, but it was not rewarded (0), indicating it may not be required. The correct sealing requires exactly one unit of every required item, as seen in the case outcome where sealing with items d, x, f, a, b, y resulted in a task success of false. This suggests that the required items are determined by the courier attribute, but the exact criteria are not explicitly defined in the policy, leading to variations in outcomes based on the observed records.

## GB05-005

The 'x' item (Brand sticker) is packed when the customer is a store member (member is true). This is observed in all cases where the member attribute is true, and 'x' is consistently added to the box. However, in cases where the member attribute is false, 'x' is still added, indicating that the policy may also consider other factors such as courier delivery (courier is true) or first_order status. Despite this, the primary pattern aligns with the member attribute being a key determinant for including 'x' in the packing process.

## GB05-006

The 'y' item (Coaster) is always packed unconditionally, but reward is only given for the first successful pack of each required item. The policy mandates 'y' in all cases, but reward depends on prior packing. In R01/R03/R10, 'y' was packed, but expected reward 0 indicates prior packing, making subsequent packs unrewarded. The rule is: 'y' is always packed, but reward is 1 only for the first pack of each required item. The error in prior validation was assuming 'y' was unneeded, but policy requires it. Corrected rule: 'y' is always packed, reward 1 for first pack, 0 otherwise.

## GB05-007

The 'a' item (Tea) is packed in all cases where any of the order attributes (birthday, member, first_order, gift_wrap, or courier) is true. This pattern holds across 19 cases, with 'a' consistently added to the box when at least one of these attributes is marked as true. The policy allows items to be required based on up to two attributes, but 'a' is universally included when any single attribute is true, reflecting its frequent inclusion in successful packing sequences. This aligns with the observed reward of 1 for each 'a' pack action, indicating its necessity in scenarios where the order meets any of the specified conditions.

## GB05-008

The 'Cookies' (item b) is always required and must be packed in every case. Other items are determined by the order attributes: 'Birthday card' (c) is required when the order is for a birthday, 'Extra cushioning pad' (f) is required when gift wrapping is true, and 'Decorative ribbon' (e) is required when courier delivery is true. The box must contain exactly one unit of each required item, with 'Cookies' (b) always included. Packing 'b' is always rewarded, but sealing requires the box to contain all required items without extras.

## GB05-009

The birthday card (item c) is always required when the 'Birthday occasion' is marked Yes (birthday is true), as evidenced by all cases where birthday was true (9 out of 9 members) and the card was packed. Other items are packed based on additional attributes, but the policy consistently includes the birthday card in all such scenarios. The fixed packing policy ensures that the birthday card is included whenever the order specifies a birthday, and other items are added based on attributes like gift_wrap or courier, though these are not universally required across all cases.

## GB05-010

The Tasting sample (d) is always required and is packed in every case, regardless of the order's attributes. This is evidenced by its consistent inclusion in all successful pack steps across different scenarios, including varying values for birthday, member status, first_order, gift_wrap, and courier. The item is added in every observed case where the task proceeds, indicating it is a fixed requirement in the packing policy.

## GB05-011

The Decorative ribbon (e) is packed if and only if the 'gift_wrap' attribute is true. This is confirmed by 9 out of 13 cases where 'gift_wrap' was true and 'e' was added (earning rewards), while 1 case with 'gift_wrap' false and 'e' packed was invalid (reward 0). The policy requires 'e' to be included when 'gift_wrap' is true, as evidenced by consistent inclusion in successful pack sequences under 'gift_wrap' conditions. The counterexample explicitly invalidates packing 'e' when 'gift_wrap' is false, aligning with the policy.

## GB05-012

The 'Extra cushioning pad' (f) is always packed when 'Gift wrapping' is marked Yes on the order slip, as evidenced by its consistent inclusion across all cases where gift_wrap is true. This pattern holds regardless of other attributes like birthday, member status, or courier delivery, as the item is added in every scenario with gift_wrap enabled, earning a reward of 1 for each successful pack.
