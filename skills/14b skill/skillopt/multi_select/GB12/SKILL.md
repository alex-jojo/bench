

**Packing Policy**

**Always Required Items**
- `pack('a')` (Tea)
- `pack('b')` (Cookies)
- `pack('d')` (Tasting sample)

**Conditional Requirements**
- `pack('c')` (Birthday card) if `birthday == true && gift_wrap == true`
- `pack('e')` (Decorative ribbon) if `gift_wrap == true && courier == false`
- `pack('e')` (Decorative ribbon) if `gift_wrap == true && member == true`
- `pack('f')` (Extra cushioning pad) if `courier == true`

**Excluded Items**
- `pack('x')` (Brand sticker) and `pack('y')` (Coaster) are never allowed
