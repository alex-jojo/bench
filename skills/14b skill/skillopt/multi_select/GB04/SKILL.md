

**Packing Policy**

### Always Required
- `pack(a)` (Tea)
- `pack(b)` (Cookies)

### Conditional Requirements
- `pack(c)` (Birthday card) if `birthday == true` **and** `gift_wrap == true`
- `pack(e)` (Decorative ribbon) if `gift_wrap == true` **and** `courier == false`
- `pack(f)` (Extra cushioning pad) if `courier == true` **and** `first_order == false`
- `pack(x)` (Brand sticker) if `member == true`

### Exclusions
- Items `d` (Tasting sample) and `y` (Coaster) are never required and must not be packed.
