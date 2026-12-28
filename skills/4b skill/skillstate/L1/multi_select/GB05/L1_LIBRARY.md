# L1 Skill Library

## GB05-001

The skill involves packing the 'Birthday card' (item 'c') when the customer is a store member (member is true), regardless of other attributes like birthday, gift_wrap, or courier. This is supported by three cases where 'c' was packed in all instances where the member was true, even when birthday was false. The policy indicates that items are required based on up to two attributes, and 'member' is the consistent factor across successful packings. Other items (e.g., 'Cookies', 'Decorative ribbon') may depend on additional attributes like 'gift_wrap' or 'courier', but 'c' is explicitly required for members. The final seal requires exactly one unit of each required item, with 'c' always included when member is true.

## GB05-002

The Tasting sample (d) is always packed in all scenarios, regardless of the order attributes. In all three cases, 'd' was added to the box despite varying values for 'birthday', 'gift_wrap', 'courier', and 'member'. This indicates that 'd' is required in every instance, independent of the specific order attributes, as evidenced by its consistent inclusion across all member cases. The policy suggests that items are required based on attributes, but 'd' is packed universally, suggesting it is always required, possibly due to a fixed policy or a default requirement not tied to specific attributes.

## GB05-003

The L1 skill for this bucket involves packing the 'Decorative ribbon' (item 'e') when 'Gift wrapping' is marked Yes, but it is not required for courier delivery. However, in cases where 'Gift wrapping' is No, packing 'e' leads to a reward of 0, indicating it is not a required item. The policy requires exactly one unit of every required item, and 'e' is sometimes included but not always necessary, as evidenced by two members (R10 and R17) where 'e' was packed but the final sealed boxes failed the task. The skill emphasizes that 'e' is conditionally required based on 'Gift wrapping' status, but the data shows it is not always needed, leading to failed outcomes when included unnecessarily.

## GB05-004

The L1 skill for the bucket involves packing items based on the order's attributes. When courier delivery is true (as in this case), the required items are determined by the policy, which evaluates each shelf item against up to two attributes. The observed case shows that packing 'f' (Extra cushioning pad) was done, but it was not rewarded (0), indicating it may not be required. The correct sealing requires exactly one unit of every required item, as seen in the case outcome where sealing with items d, x, f, a, b, y resulted in a task success of false. This suggests that the required items are determined by the courier attribute, but the exact criteria are not explicitly defined in the policy, leading to variations in outcomes based on the observed records.

## GB05-005

The 'x' item (Brand sticker) is packed when the customer is a store member (member is true). This is observed in all cases where the member attribute is true, and 'x' is consistently added to the box. However, in cases where the member attribute is false, 'x' is still added, indicating that the policy may also consider other factors such as courier delivery (courier is true) or first_order status. Despite this, the primary pattern aligns with the member attribute being a key determinant for including 'x' in the packing process.

## GB05-006

The 'y' item (Coaster) is always packed regardless of order attributes, as evidenced by its inclusion in all three cases (R01, R03, R10). The policy requires packing 'y' unconditionally, while other items depend on specific attributes like 'gift_wrap' (true) or 'member' (true). Sealing occurs only when the box contains exactly one unit of every required item, with 'y' consistently added in all scenarios. The fixed packing policy ensures 'y' is always included, and sealing is validated by the final box's contents matching the required items.

## GB05-007

The 'a' item (Tea) is packed in all cases where any of the order attributes (birthday, member, first_order, gift_wrap, or courier) is true. This pattern holds across 19 cases, with 'a' consistently added to the box when at least one of these attributes is marked as true. The policy allows items to be required based on up to two attributes, but 'a' is universally included when any single attribute is true, reflecting its frequent inclusion in successful packing sequences. This aligns with the observed reward of 1 for each 'a' pack action, indicating its necessity in scenarios where the order meets any of the specified conditions.

## GB05-008

The 'Cookies' (item b) is always required and must be packed in every case. Other items are determined by the order attributes: 'Birthday card' (c) is required when the order is for a birthday, 'Extra cushioning pad' (f) is required when gift wrapping is true, and 'Decorative ribbon' (e) is required when courier delivery is true. The box must contain exactly one unit of each required item, with 'Cookies' (b) always included. Packing 'b' is always rewarded, but sealing requires the box to contain all required items without extras.

## GB05-009

The birthday card (item c) is always required when the 'Birthday occasion' is marked Yes (birthday is true), as evidenced by all cases where birthday was true (9 out of 9 members) and the card was packed. Other items are packed based on additional attributes, but the policy consistently includes the birthday card in all such scenarios. The fixed packing policy ensures that the birthday card is included whenever the order specifies a birthday, and other items are added based on attributes like gift_wrap or courier, though these are not universally required across all cases.

## GB05-010

The Tasting sample (d) is always required and is packed in every case, regardless of the order's attributes. This is evidenced by its consistent inclusion in all successful pack steps across different scenarios, including varying values for birthday, member status, first_order, gift_wrap, and courier. The item is added in every observed case where the task proceeds, indicating it is a fixed requirement in the packing policy.

## GB05-011

The Decorative ribbon (e) is packed when the 'gift_wrap' attribute is true. This is evidenced by 9 out of 13 cases where 'gift_wrap' was true and 'e' was added to the box, earning a reward for the first pack. The policy requires 'e' to be included in the box when gift wrapping is requested, as confirmed by the consistent inclusion of 'e' in successful pack sequences under 'gift_wrap' conditions.

## GB05-012

The 'Extra cushioning pad' (f) is always packed when 'Gift wrapping' is marked Yes on the order slip, as evidenced by its consistent inclusion across all cases where gift_wrap is true. This pattern holds regardless of other attributes like birthday, member status, or courier delivery, as the item is added in every scenario with gift_wrap enabled, earning a reward of 1 for each successful pack.
