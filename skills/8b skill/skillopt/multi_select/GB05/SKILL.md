

## Always Required Items
- **a** (Tea) is required.
- **b** (Cookies) is required.

## Conditional Items
- **c** (Birthday card): Required if `birthday == true`
- **d** (Tasting sample): Required if `courier == true`
- **e** (Decorative ribbon): Required if `birthday == true`
- **f** (Extra cushioning pad): Required if `courier == true` **and** `gift_wrap == true`

## Exclusions
- **x** (Brand sticker): Required only if `member == true` **or** `gift_wrap == true`
- **y** (Coaster): Excluded unless explicitly required by attribute combinations

### Sealing
- Call `seal()` only when box contains exactly one unit of every required item and no other items
