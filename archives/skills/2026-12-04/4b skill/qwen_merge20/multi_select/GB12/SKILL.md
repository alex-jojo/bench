

```markdown
# Gift Box Packing and Sealing Skill for Instance GB12

## Application Procedure

1. **Initialize** an empty box.
2. **Evaluate** the current order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`.
3. **Pack items** based on the following conditions:
   - **a (Tea)**: Required if `member` is true, `first_order` is true, `birthday` is true and `gift_wrap` is false, or `courier` is true and `gift_wrap` is false.
   - **b (Cookies)**: Required if `member` is true, `first_order` is true, `birthday` is true and `gift_wrap` is false, or `courier` is true and `gift_wrap` is false.
   - **c (Birthday card)**: Required if `birthday` is true and `gift_wrap` is false, or `birthday` is true and `courier` is true.
   - **d (Tasting sample)**: Required if `courier` is true and `gift_wrap` is false, or `courier` is true and `birthday` is true.
   - **e (Decorative ribbon)**: Required if `gift_wrap` is true, or `courier` is true and `birthday` is true.
   - **f (Extra cushioning pad)**: Required if `courier` is true, or `gift_wrap` is true and `first_order` is true.
   - **x (Brand sticker)**: Required if `member` is true and `gift_wrap` is true.
   - **y (Coaster)**: Not required in any profile based on available evidence.
4. **Seal** the box **only** when it contains exactly one unit of each required item and no other items.

## Conditional Rules

- **a (Tea)**:
  - **Required** if `member` is true, `first_order` is true, `birthday` is true and `gift_wrap` is false, or `courier` is true and `gift_wrap` is false.
  - **Not required** if `birthday` is false and `gift_wrap` is true (e.g., R04, R10, R17).

- **b (Cookies)**:
  - **Required** if `member` is true, `first_order` is true, `birthday` is true and `gift_wrap` is false, or `courier` is true and `gift_wrap` is false.
  - **Not required** if `birthday` is false and `gift_wrap` is true (e.g., R04, R10, R17).

- **c (Birthday card)**:
  - **Required** if `birthday` is true and `gift_wrap` is false, or `birthday` is true and `courier` is true.
  - **Not required** if `birthday` is false (e.g., R01, R03, R05, R07, R09, R11, R12, R13, R14, R15, R16, R18, R19, R20).

- **d (Tasting sample)**:
  - **Required** if `courier` is true and `gift_wrap` is false, or `courier` is true and `birthday` is true.
  - **Not required** if `courier` is false and `gift_wrap` is true (e.g., R01, R03, R05, R07, R08, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

- **e (Decorative ribbon)**:
  - **Required** if `gift_wrap` is true, or `courier` is true and `birthday` is true.
  - **Not required** if `gift_wrap` is false and `courier` is false (e.g., R01, R03, R05, R07, R08, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

- **f (Extra cushioning pad)**:
  - **Required** if `courier` is true, or `gift_wrap` is true and `first_order` is true.
  - **Not required** if `courier` is false and `gift_wrap` is false (e.g., R01, R03, R05, R07, R08, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

- **x (Brand sticker)**:
  - **Required** if `member` is true and `gift_wrap` is true.
  - **Not required** if `member` is false (e.g., R01, R03, R05, R07, R08, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

- **y (Coaster)**:
  - **Not required** in any profile based on available evidence.

## Unresolved Cases

- **d (Tasting sample)**: Conflicting evidence exists between R01/R02/R03/R05/R07/R08/R09/R10/R15/R16/R17/R18 and R04/R11/R12/R13/R14/R19/R20. The inclusion of d depends on untested conditions.
- **e (Decorative ribbon)**: Conflicting evidence exists between R02/R06/R10/R11/R12/R13/R14/R17 and R01/R03/R05/R07/R08/R11/R12/R13/R14/R15/R16/R17/R18/R19/R20. The inclusion of e depends on untested conditions.
- **x (Brand sticker)**: Conflicting evidence exists between R11/R12/R13/R14 and R01/R03/R05/R07/R08/R11/R12/R13/R14/R15/R16/R17/R18/R19/R20. The inclusion of x depends on untested conditions.
- **y (Coaster)**: No evidence supports its inclusion in any profile.

## Notes
- **Sealing** is only allowed when the box contains exactly one unit of each required item and no others.
- **Packing order** is unrestricted; items cannot be removed once packed.
- **Failed submissions** are treated as evidence against the outcome for the observed case only.
```