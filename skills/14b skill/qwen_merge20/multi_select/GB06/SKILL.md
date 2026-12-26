

# Gift Box Packing Policy for GB06

## Application Procedure

1. **Check Order Attributes**: Confirm the values of `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` from the order slip.
2. **Pack Required Items**:
   - **c (Birthday card)**: Include if `birthday` is true.
   - **e (Decorative ribbon)**: Include if `gift_wrap` is true.
   - **f (Extra cushioning pad)**: Include if `courier` is true.
   - **d (Tasting sample)**: Include if `first_order` is true.
   - **a (Tea)** and **b (Cookies)**: Include if `first_order` is true.
3. **Avoid Unneeded Items**:
   - Do not include **x (Brand sticker)**, **y (Coaster)**, or other items unless explicitly required by additional attributes (no evidence supports their inclusion in this profile).
4. **Seal the Box**: Only after all required items are packed (exactly one unit each) and no unneeded items are added.

---

## Conditional Rules

| Item | Required When | Evidence |
|------|----------------|----------|
| **c** (Birthday card) | `birthday: true` | ✅ Confirmed in R04, R07, R17, R19 |
| **e** (Decorative ribbon) | `gift_wrap: true` | ✅ Confirmed in R04, R06, R07, R20 |
| **f** (Extra cushioning pad) | `courier: true` | ✅ Confirmed in R06, R07, R11, R18 |
| **d** (Tasting sample) | `first_order: true` | ✅ Confirmed in R01, R05, R06, R14, R17 |
| **a** (Tea) | `first_order: true` | ✅ Confirmed in R01, R02, R05, R06, R14, R17 |
| **b** (Cookies) | `first_order: true` | ✅ Confirmed in R01, R02, R05, R06, R14, R17 |
| **x** (Brand sticker) | **No conditions confirmed** | ❌ Not required in observed cases (R04, R10, R15) |
| **y** (Coaster) | **No conditions confirmed** | ❌ Not required in observed cases (R04, R10, R15) |

---

## Unresolved Uncertainty

1. **a (Tea) and b (Cookies)**: While consistently linked to `first_order: true`, some sources (R03, R09) suggest they may also be required under other conditions (e.g., `gift_wrap: true`). No definitive rule excludes alternative dependencies.
2. **d (Tasting sample)**: Its inclusion for `first_order: true` is supported, but no evidence confirms if it is required for other attributes (e.g., `member: true`).
3. **x (Brand sticker) and y (Coaster)**: No evidence confirms or denies their inclusion under any tested conditions. Their rules remain untested.
4. **e (Decorative ribbon)**: Confirmed for `gift_wrap: true`, but no data confirms if it is required exclusively for this condition (R02, R06).
5. **f (Extra cushioning pad)**: Confirmed for `courier: true`, but no data confirms if it is required exclusively for this condition (R11, R18).

---

## Constraints

- **Task Success**: The box must contain **exactly** the required items (no extras) to achieve `task_success: true`.
- **Reward Rules**: The first successful pack of a required item earns 1 point. Unneeded items or extra copies earn 0.
- **Sealing**: Only allowed when the box contains **exactly** one unit of each required item and **no other items**.

---

## Example Trajectory

- **Order Attributes**: `birthday: false`, `first_order: true`, `gift_wrap: false`, `courier: false`, `member: false`
- **Required Items**: `a (Tea)`, `b (Cookies)`, `d (Tasting sample)`
- **Unneeded Items**: `c`, `e`, `f`, `x`, `y`
- **Procedure**: Pack `a`, `b`, `d` → Seal the box.

---

## Notes

- This skill is based on **20 observed trajectories** for GB06. Rules are derived from consistent patterns across sources.
- Conflicts between sources are resolved by prioritizing **confirmed conditions** (e.g., `birthday: true` → `c` required) over untested hypotheses (e.g., `a` and `b` possibly required for `gift_wrap: true`).
- Unresolved cases are explicitly noted to avoid overgeneralization.