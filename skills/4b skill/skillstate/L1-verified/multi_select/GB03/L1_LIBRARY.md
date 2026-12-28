# L1 Skill Library

## GB03-001

The 'Birthday card' (item c) is packed when the order's 'birthday' attribute is true. This is evidenced by cases where 'birthday' was marked true (R01, R06) and the card was included in the box, while cases with 'birthday' false (R02, R07) did not include it. The policy requires item c only when the 'birthday' occasion is specified, as confirmed by the observed patterns across four member records. Other attributes like 'member', 'courier', or 'gift_wrap' do not influence this specific item's inclusion.

## GB03-002

The gift box must include the Birthday card (c) when the order is for a birthday occasion (birthday: true). Core items like Tea (a), Cookies (b), Tasting sample (d), and Decorative ribbon (e) are always included. If courier delivery (courier: true), add Extra cushioning pad (f) and Brand sticker (x). Coaster (y) is added only when courier is false. The policy ensures exactly one unit of each required item, with no extra items unless specified by attributes. The seal is called only when the box contains all required items without excess.

## GB03-003

The gift box must include the birthday card (c) when the 'birthday' attribute is true. The decorative ribbon (e) is required when the 'courier' attribute is true. The 'birthday' attribute alone does not trigger 'e'. Other items are packed based on the order's attributes, with 'e' being included only when 'courier' is true. The policy is fixed, and 'e' is not conditionally required by 'birthday' alone. The counterexamples in the feedback suggest inconsistent application of the rule, but the correct policy aligns with 'courier' being the sole trigger for 'e'.

## GB03-004

The gift box must include a (Tea), b (Cookies), e (Decorative ribbon), f (Extra cushioning pad), and x (Brand sticker). If the order is for a birthday (birthday: true), include d (Tasting sample); otherwise, include c (Birthday card). Courier delivery (courier: true) ensures essential items are included. The final seal is completed only when the box contains exactly one unit of each required item, with no extras or missing items. The policy mandates that 'f' is always required for courier delivery, and 'd' or 'c' are conditionally included based on birthday status. However, the inclusion of 'c' when birthday is true (as in profile-27) contradicts this rule, indicating a potential inconsistency in the policy's application.

## GB03-005

The 'x' (Brand sticker) is consistently added to the box across all cases, regardless of order attributes, as evidenced by its presence in every state transition. Other items like 'c' (Birthday card) are included when the order's 'birthday' is true, and 'd' (Tasting sample) appears in cases where 'courier' is true. However, the presence of 'x' is not tied to any specific attribute and is always added, as shown in the condition statistics where it appears in all four members' states. The policy requires that shelf items be packed based on attributes, but 'x' is universally included, suggesting it may be a fixed requirement regardless of order details.

## GB03-006

The Coaster (y) was packed in three cases (R01, R09, R19) but never included in the final sealed box, indicating it is not a required item. In all cases, the Coaster was added to the box during packing, but the final sealed boxes contained no Coaster, resulting in a reward of 0 for the pack(y) action. This suggests the Coaster is not required by any of the five attributes (birthday, member, first_order, gift_wrap, courier) and packing it is an extra step that does not contribute to task success. The policy requires only items tied to specific order attributes, and the Coaster’s inclusion in the box during packing (but absence in the final sealed state) confirms it is not a required item.

## GB03-007

The gift box must include Tea (a) as a default item, Birthday card (c) when the order is for a birthday, Decorative ribbon (e) and Extra cushioning pad (f) when gift wrapping is requested, Brand sticker (x) for members, and Tasting sample (d) or Coaster (y) based on courier delivery. These items are determined by the order's attributes, with Tea and Cookies (b) always included, and other items added based on specific conditions such as birthday, gift wrap, member status, and courier delivery. The policy ensures that required items are packed according to the order's attributes, with Tea (a) consistently present across all cases, while other items vary based on the order's characteristics.

## GB03-008

The 'Cookies' (item b) is always required in the packing process, as evidenced by its consistent inclusion in all successful boxes across the observed cases. Other items are packed based on the order's attributes: 'Birthday card' (c) is required when the order has a 'Birthday occasion', 'Decorative ribbon' (e) is required when 'Gift wrapping' is marked, and 'Brand sticker' (x) is required when 'Courier' delivery is selected. However, the fixed packing policy ensures that 'Cookies' (b) is always included, regardless of other attributes, as it is the only item consistently packed in all successful outcomes.

## GB03-009

The 'Birthday card' (item c) is always required when the 'birthday' attribute is true, as evidenced by its consistent packing in all five cases where birthday was marked Yes. The pack('c') action earns a reward of 1 in every such scenario, confirming its necessity for birthday occasions. The policy dictates that items are required based on up to two attributes, and 'c' is exclusively tied to the 'birthday' condition. Other items may be required for different attributes, but 'c' is always included when birthday is true, as shown in cases R03, R05, R11, R13, and R19.

## GB03-010

The Tasting sample (d) is always packed into the gift box, as evidenced by its consistent inclusion in all successful packing actions across different order configurations. This item is required regardless of the order's birthday, member, first_order, gift_wrap, or courier attributes, as it was rewarded in every case where it was packed. The fixed packing policy mandates the inclusion of d in every scenario, ensuring it is always present in the box before sealing.

## GB03-011

The required items for packing the gift box are the decorative ribbon (e) due to the 'gift_wrap' attribute being true in all cases. Additionally, the items tea (a), cookies (b), and tasting sample (d) are consistently required across all successful attempts. The birthday card (c) is included only when the 'birthday' attribute is true. The packing policy ensures that exactly one unit of each required item is present in the box before sealing, with no extra items or missing required components.

## GB03-012

The 'Extra cushioning pad' (item 'f') is packed exclusively when 'gift_wrap' is true, as per the fixed policy. In-bucket examples (6 cases) show 'f' is packed with 'gift_wrap' true and rewarded 1, aligning with the policy. Cross-feedback examples (2 cases) involve 'gift_wrap' false but 'f' packed, resulting in 0 reward, confirming invalid packing. These counterexamples do not alter the core policy, which mandates 'f' inclusion only when 'gift_wrap' is explicitly true. The policy is consistently enforced in successful attempts, with no contradictions in the recorded evidence.
