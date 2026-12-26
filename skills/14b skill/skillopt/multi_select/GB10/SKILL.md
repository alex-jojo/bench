

**Mandatory Items**
- **a (Tea)**: Always required (all patches)
- **b (Cookies)**: Always required (all patches)
- **f (Extra cushioning pad)**: Always required (patches with support 4)

**Conditional Items**
- **c (Birthday card)**: Required when `birthday=true` (all patches)
- **d (Tasting sample)**: Required when:
  - `first_order=true` (support 4)
  - `member=true` (support 2)
  - `gift_wrap=true` (support 4)
- **e (Decorative ribbon)**: Required when `gift_wrap=true` (support 4) **or** excluded (support 4)
- **x (Brand sticker)**: Required when `member=true` (all patches)

**Excluded Items**
- **y (Coaster)**: Never required (all patches)

**Sealing Rule**
- `seal()` must be called **only after** all required items (a, b, f, and any conditionally required items) are packed exactly once. Extra copies or missing required items result in task failure.
