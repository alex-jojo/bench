

## Policy Evaluation Rules

Before packing any item, evaluate it against the order's attributes using the store's fixed policy:
1. Check if the item is **always required** (e.g., gift_wrap=Yes requires specific items)
2. Check if the item is **never required** (e.g., Birthday card when birthday=No)
3. Check if the item is required based on **at most two attributes** (e.g., member=true AND first_order=true might require specific items)

Only pack items that meet the policy's criteria for the current order attributes.

## Packing Policy Rules

Each item has specific inclusion conditions based on order attributes:
- **c (Birthday card)**: Required if `birthday` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **a (Tea)**: Required if `member` is true **and** `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **d (Tasting sample)**: Required if `gift_wrap` is true **and** `courier` is false.
- **x (Brand sticker)**: Never required.
- **y (Coaster)**: Required if `member` is true **and** `first_order` is false.

### Packing Order
While packing order is unrestricted, all successful attempts completed by packing required items first followed by sealing in the final step.

## Packing Validation Checklist
Before sealing:
1. Verify all items in the box match attribute-based requirements
2. Ensure no duplicates of required items
3. Confirm no items are included that violate attribute rules
4. Cross-reference with the order's fact definitions
