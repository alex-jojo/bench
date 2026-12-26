

# Gift-Packing Skill for Store Instance (GB05)

## Application Procedure

1. **Pack required items** based on observed attributes:
   - **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**: Required when `first_order` is true (confirmed by R01, R14, R20 with reward=1 for first successful packs).
   - **c (Birthday card)**: Required when `birthday` is true (confirmed by R01, R06, R07, R12 with reward=1 for first successful pack).
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by R01, R06, R07, R19 with reward=1 for first successful pack).
   - **f (Extra cushioning pad)**: Required when `courier` is true (observed in R06, R08, R13, but no reward data; unresolved if this is a rule or coincidental inclusion).

2. **Exclude unneeded items**:
   - **y (Coaster)**: **Never required** (R01: inclusion caused task failure with reward=0; R10: packed with reward=0 when `first_order`=false).
   - **x (Brand sticker)**: **Not required** in most cases (R10: packed with reward=0 when `member`=true; R17: packed with reward=0 when `member`=true).
   - **d (Tasting sample)**: **Only required when `first_order`=true** (R14, R20: reward=1 for first pack; R19: packed without reward when `first_order`=true and task failed).
   - **f (Extra cushioning pad)**: **Unresolved** (R06, R08: packed when `courier`=true but no reward; R13: excluded when `courier`=false).

3. **Seal the box** only when:
   - All required items are present (exactly one unit of each).
   - No unneeded items (e.g., `y`, `x`) are included.
   - The box contains **no duplicates** (each item is packed once).

---

## Conditional Rules

| Item | Required When | Evidence | Notes |
|------|---------------|----------|-------|
| **a (Tea)** | `first_order`=true | R01, R14, R20 (reward=1 for first pack) | Always required for first orders |
| **b (Cookies)** | `first_order`=true | R01, R14, R20 (reward=1 for first pack) | Always required for first orders |
| **c (Birthday card)** | `birthday`=true | R01, R06, R07, R12 (reward=1 for first pack) | Never required if `birthday`=false |
| **d (Tasting sample)** | `first_order`=true | R14, R20 (reward=1 for first pack) | Not required if `first_order`=false |
| **e (Decorative ribbon)** | `gift_wrap`=true | R01, R06, R07, R19 (reward=1 for first pack) | Never required if `gift_wrap`=false |
| **f (Extra cushioning pad)** | `courier`=true | R06, R08, R13 (packed but no reward) | **Unresolved**: May be required for courier delivery |
| **x (Brand sticker)** | **Never** | R10, R17 (packed with reward=0) | Not required under any observed conditions |
| **y (Coaster)** | **Never** | R01, R10 (packed with reward=0; caused task failure) | Exclusion confirmed by failed attempts |

---

## Unresolved Cases

- **`f (Extra cushioning pad)`**: No definitive rule for inclusion (R06, R08, R13 show packing when `courier`=true but no reward; R13 shows exclusion when `courier`=false). Requires additional data to confirm if it is required for `courier`=true.
- **`d (Tasting sample)`**: May be required under other conditions (e.g., `first_order`=true and `gift_wrap`=true), but no evidence from other trajectories.
- **`a (Tea)` and `b (Cookies)`**: Could be required under other attributes (e.g., `member`=true or `courier`=true), but no evidence in the provided sources.
- **`x (Brand sticker)` and `y (Coaster)`**: No evidence of inclusion under any conditions; exclusion confirmed by failed attempts.

---

## Example Scenarios

### Scenario 1: `first_order`=true, `birthday`=false, `gift_wrap`=false, `courier`=false
- **Pack**: a (Tea), b (Cookies), d (Tasting sample)
- **Seal** after confirming no unneeded items.

### Scenario 2: `birthday`=true, `gift_wrap`=true, `courier`=true
- **Pack**: c (Birthday card), e (Decorative ribbon), f (Extra cushioning pad) **(if confirmed)**, and optionally a (Tea), b (Cookies), d (Tasting sample) **(if required)**.
- **Seal** only after verifying exact item counts.

### Scenario 3: `first_order`=false, `courier`=true
- **Pack**: f (Extra cushioning pad) **(if confirmed)**.
- **Seal** after confirming no unneeded items.

---

## Constraints

- **Failed submissions** (e.g., R01, R10) confirm that unneeded items like `y` or `x` reduce `task_success`.
- **Reward data** (e.g., R01: 1 for a, b, d; 0 for y) confirms required items and excludes unneeded ones.
- **Duplicates** (e.g., multiple a, b, d) are allowed in the box but **must be sealed only once**.