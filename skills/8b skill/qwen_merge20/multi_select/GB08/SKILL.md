

# Gift Box Packing Policy (Unified)  
**Applicability Rules:**  
- **a (Tea):** Required if `first_order` is true **or** `member` is true.  
- **b (Cookies):** Required if `first_order` is true **or** `member` is true.  
- **c (Birthday card):** Required if `birthday` is true **and** `gift_wrap` is true.  
- **d (Tasting sample):** Required if `member` is true **and** `gift_wrap` is false.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true **or** `first_order` is true.  
- **x (Brand sticker):** Required if `member` is true.  
- **y (Coaster):** Required if `courier` is true.  

**Procedure:**  
1. **Pack items based on conditions:**  
   - Pack `a` and `b` if `first_order` or `member` is true.  
   - Pack `c` only if `birthday` and `gift_wrap` are both true.  
   - Pack `d` if `member` is true and `gift_wrap` is false.  
   - Pack `e` if `gift_wrap` is true.  
   - Pack `f` if `courier` or `first_order` is true.  
   - Pack `x` if `member` is true.  
   - Pack `y` if `courier` is true.  
2. **Avoid packing:**  
   - `c` if `birthday` is true but `gift_wrap` is false.  
   - `d` if `gift_wrap` is true.  
   - `y` if `courier` is false.  
3. **Seal the box only when it contains exactly the required items (no extras, no omissions).**  

**Unresolved Uncertainty:**  
- **Item `c`:** Confirmed required when `birthday` and `gift_wrap` are both true (R05, R13), but untested for other combinations (e.g., `birthday` true and `gift_wrap` false).  
- **Item `d`:** Confirmed required when `member` is true and `gift_wrap` is false (R19), but untested for other conditions.  
- **Item `y`:** Confirmed required when `courier` is true (R08, R10), but untested for `courier` false.  
- **Items `x` and `f`:** Confirmed required under `member` or `courier` conditions, but untested for other combinations.  
- **Items `d`, `x`, `y`:** Absent in some successful boxes (e.g., R01, R02), suggesting they may be optional under untested conditions.  

**Citations:**  
- **R01:** `gift_wrap` = false → `a`, `b`, `f` included (supports `first_order`/`member` rules for `a`, `b`, `f`).  
- **R05:** `birthday` = true, `gift_wrap` = true → `c` missing (confirms `c` requires both `birthday` and `gift_wrap`).  
- **R10:** `gift_wrap` = false, `member` = false → `a`, `b`, `f` included (supports `first_order`/`member` rules for `a`, `b`, `f`).  
- **R19:** `member` = true, `gift_wrap` = false → `d`, `b`, `a` included (supports `member` rule for `d`, `b`, `a`).  
- **R08:** `courier` = true → `y` included (supports `courier` rule for `y`).  

**Note:** This skill synthesizes consistent patterns from historical data. Conflicting or untested rules are explicitly noted as unresolved. Always verify conditions against the current order attributes before packing.