

## Item Requirement Rules
Evaluate each shelf item against order attributes using these rules:
- **c (Birthday card)**: Required if `birthday` is true
- **f (Extra cushioning pad)**: Required if `courier` is true
- **y (Coaster)**: Required if `gift_wrap` is true
- **e (Decorative ribbon)**: Required if `gift_wrap` is true
- **x (Brand sticker)**: Required if `member` is true and `first_order` is true
- **d (Tasting sample)**: Required if `first_order` is true
- **a (Tea)**: Always required
- **b (Cookies)**: Always required

## Exclude Unneeded Items
Do not pack any item that is not explicitly required by the order's attributes. Even if an item seems related (e.g., decorative ribbon for gift wrap), verify it matches the policy's inclusion rules.

## Sealing Protocol
Only call `seal()` when:
1. Box contains exactly one unit of every required item
2. No items are present that are not required by the order attributes
3. All required items have been verified against the current order's attributes

## Execution Strategy
1. Pack core items (a/b/d) first
2. Add conditional items based on order attributes
3. Seal only when all required items are included (no duplicates, no missing staples)
