

# Gift Box Packing Skill for GB04

---

## **Application Procedure**

1. **Check Order Attributes**: Evaluate the current order's attributes (`birthday`, `gift_wrap`, `courier`, `member`, `first_order`) from the order slip.
2. **Pack Required Items**:
   - **`c` (Birthday card)**: Always include if `birthday` is **true**.
   - **`e` (Decorative ribbon)**: Always include if `gift_wrap` is **true**.
   - **`f` (Extra cushioning pad)**: Always include if `courier` is **true**.
   - **`a` (Tea)** and **`b` (Cookies)**: Include **if `gift_wrap` is true** (tentative, supported by R10, R14, R19). **Uncertain** if required under other conditions (e.g., `first_order` or `member`).
   - **`d` (Tasting sample)**: Include **if `first_order` is true** or `member` is true (uncertain; supported by R15, R16, R17).
3. **Exclude Unneeded Items**: Do not pack **`x` (Brand sticker)**, **`y` (Coaster)**, or **`d` (Tasting sample)** unless their inclusion is explicitly tied to confirmed conditions (e.g., `first_order`, `member`, or `gift_wrap`).
4. **Seal the Box**: Only after all required items are included **once** and **no extras** are present. Reserve the final call for `seal()`.

---

## **Conditional Rules**

| Item | Required When | Evidence | Uncertainty |
|------|----------------|----------|-------------|
| **c** | `birthday: true` | ✅ R01, R03, R07, R14, R18, R20 | None |
| **e** | `gift_wrap: true` | ✅ R08, R10, R14, R18, R19 | None |
| **f** | `courier: true` | ✅ R02, R05, R06, R12, R15, R20 | None |
| **a** | `gift_wrap: true` | ✅ R10, R14, R19 | Uncertain if required under other conditions (e.g., `first_order` or `member`) |
| **b** | `gift_wrap: true` | ✅ R10, R14, R19 | Uncertain if required under other conditions (e.g., `first_order` or `member`) |
| **d** | `first_order: true` or `member: true` | ✅ R15, R16, R17 | Uncertain; no definitive rule confirmed |
| **x, y** | None | ❌ R01, R02, R03, R07, R10, R15, R16, R19 | No evidence of inclusion |

---

## **Unresolved Cases**

1. **`a` (Tea) and `b` (Cookies)**:  
   - **Conflict**: Some sources (R02, R07) suggest they are always required, while others (R10, R14, R19) link them to `gift_wrap`.  
   - **Resolution**: Tentatively include them when `gift_wrap` is true, but further data is needed to confirm if they are baseline items or conditionally required.

2. **`d` (Tasting sample)**:  
   - **Conflict**: Included in R15 (first_order: true) and R17 (member: true), but excluded in other cases.  
   - **Resolution**: Tentatively include if `first_order` or `member` is true, but this remains unconfirmed.

3. **`x` (Brand sticker) and `y` (Coaster)**:  
   - **Conflict**: No evidence of inclusion in any source.  
   - **Resolution**: Exclude unless additional attributes (e.g., `member`, `first_order`) are confirmed to trigger their inclusion.

---

## **Constraints**

- **Task Success**: Only achieved if the box contains **exactly one unit of each required item** (no duplicates or extras).  
- **Reward Rules**:  
  - First successful pack of required items (`c`, `e`, `f`, `a`, `b`, `d`) earns **1 point**.  
  - First pack of unneeded items (`x`, `y`, `d` if unconfirmed) earns **0 points**.  
  - `seal()` always earns **0 points** unless the box is correct.

---

## **Example Trajectory**

**R07**:  
- `birthday: true`, `gift_wrap: false`, `courier: false`  
- **Required Items**: `c` (Birthday card)  
- **Incorrectly Packed**: `e`, `f`, `x`, `y`, `d` (0 rewards)  
- **Task Failure**: Missing `c` (required) and including unneeded items.  

**Corrected Box**:  
```json
["c"]
```

---

## **Final Notes**

- **Single Example Limitation**: Rules for `a`, `b`, and `d` are **provisional** and require validation against additional episodes.  
- **Avoid Premature Sealing**: Seal only after confirming all required items are included and no unneeded items are present.