

```markdown
# Gift Box Packing Skill (Instance GB02)

## Applicability Rules

### Required Items
- **a (Tea)**: Required when `first_order` is true (confirmed by R01, R02, R03, R05, R10, R12, R15, R17, R19, R20). May also be tied to `gift_wrap` or `member` (R04, R07, R14, R17, R19, R20).
- **b (Cookies)**: Required when `first_order` is true (confirmed by R01, R02, R03, R05, R10, R12, R15, R17, R19, R20). May also be tied to `gift_wrap` or `member` (R04, R07, R14, R17, R19, R20).
- **c (Birthday card)**: Required when `birthday` is true (confirmed by R01, R03, R08, R09, R11, R19). Exclusion when `birthday` is false (R15, R19).
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by R01, R02, R03, R07, R09, R11, R17, R19, R20).
- **f (Extra cushioning pad)**: Required when `courier` is true (confirmed by R05, R06, R10, R12, R14, R16, R18, R20).

### Never Required Items
- **x (Brand sticker)**: Never required (confirmed by R01, R06, R15, R18).
- **y (Coaster)**: Never required (confirmed by R10, R15, R18).

### Unresolved Cases
- **d (Tasting sample)**: No consistent rule (included in R04, R07, R14, R16, R17, R20 but not in others; no reward data).
- **Other items (x, y)**: Confirmed never required.
- **Interactions**: Unclear if `member` or `courier` affect `a`, `b`, or `e` (R04, R07, R14, R17, R19, R20).
- **Conditional exclusions**: No evidence for `a`, `b`, or `e` being optional under specific attributes (e.g., `courier: false`).

---

## Packing and Sealing Procedure

1. **Check Order Attributes**:
   - If `first_order` is true: Pack **a (Tea)** and **b (Cookies)**.
   - If `birthday` is true: Pack **c (Birthday card)**.
   - If `gift_wrap` is true: Pack **e (Decorative ribbon)**.
   - If `courier` is true: Pack **f (Extra cushioning pad)**.

2. **Avoid Unneeded Items**:
   - Do **not** pack **x (Brand sticker)** or **y (Coaster)** under any observed conditions (R01, R06, R10, R15, R18).

3. **Sealing**:
   - Seal the box **only when** it contains exactly one unit each of required items (a, b, c, e, f) **and no other items**.
   - Ensure the box matches the **observed order attributes** (e.g., `first_order`, `birthday`, `gift_wrap`, `courier`).

---

## Unresolved Uncertainties

- **a (Tea) and b (Cookies)**: May be required under combinations of `first_order`, `gift_wrap`, or `member` (R04, R07, R14, R17, R19, R20). No definitive rule for non-`first_order` cases.
- **d (Tasting sample)**: No confirmed inclusion or exclusion rules (R04, R07, R14, R16, R17, R20).
- **e (Decorative ribbon) and f (Extra cushioning pad)**: May be required for `gift_wrap` or `courier` alone, but untested in non-`first_order` or non-`birthday` scenarios (R07, R17, R19, R20).
- **c (Birthday card)**: May be required only when `gift_wrap` is true (R19), but this remains unconfirmed.

---

## Cited Evidence

- **R01, R02, R03, R10, R12, R15, R17, R20**: Confirm `a`, `b`, `c`, `e`, `f` as required under specific attributes.
- **R06, R10, R15, R18**: Confirm `x` and `y` are never required.
- **R04, R07, R14, R16, R19, R20**: Highlight uncertainties in `a`, `b`, `d`, `e`, `f` inclusion rules.

> Note: This skill is based on observed patterns and must be validated against additional trajectories to resolve ambiguities.
```