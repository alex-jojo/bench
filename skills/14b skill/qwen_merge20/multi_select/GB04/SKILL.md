

# Gift Box Packing Skill (Instance: GB04)

## Application Procedure

1. **Initialize**: Start with an empty box.
2. **Pack Required Items**: 
   - Pack **a (Tea)** and **b (Cookies)** if `first_order` is true (confirmed in R01, R03, R09, R10, R12, R17, R19).  
   - Pack **c (Birthday card)** if `birthday` is true (R08, R14, R18), but note uncertainty in R01 (failed task despite `birthday`: true).  
   - Pack **e (Decorative ribbon)** if `gift_wrap` is true (R08, R14, R18), but R01 shows failure when `gift_wrap`: false and e was included.  
   - Pack **f (Extra cushioning pad)** if `courier` is true (R04, R06, R17, R20).  
   - Pack **d (Tasting sample)** if `first_order` and `member` are both true (R11).  
3. **Exclude Unneeded Items**:  
   - **x (Brand sticker)**, **y (Coaster)**, **d** (unless `first_order` and `member` are true), **e** (unless `gift_wrap` is true), **c** (unless `birthday` is true) are excluded by default.  
4. **Seal**: Call `seal()` only when the box contains **exactly one unit of all required items** and **no unneeded items**.

---

## Conditional Rules

| **Item**       | **Required When**                                                                 | **Evidence**                                                                 | **Uncertainty**                                                                 |
|----------------|-----------------------------------------------------------------------------------|------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| **a (Tea)**     | `first_order` is true.                                                           | R01, R03, R09, R10, R12, R17, R19.                                           | Some sources (R04, R08) suggest `gift_wrap` may also trigger inclusion.         |
| **b (Cookies)** | `first_order` is true.                                                           | R01, R03, R09, R10, R12, R17, R19.                                           | Similar to `a`, possible link to `gift_wrap` (R04, R08).                        |
| **c (Birthday card)** | `birthday` is true.                                                           | R08, R14, R18.                                                             | R01 shows failure when `birthday`: true but `c` was included (reward 0).        |
| **d (Tasting sample)** | `first_order` and `member` are both true.                                      | R11.                                                                         | No evidence for other combinations (e.g., `first_order`: false).               |
| **e (Decorative ribbon)** | `gift_wrap` is true.                                                         | R08, R14, R18.                                                             | R01 shows failure when `gift_wrap`: false but `e` was included.                |
| **f (Extra cushioning pad)** | `courier` is true.                                                           | R04, R06, R17, R20.                                                        | R12 failed when `courier`: true but `f` was excluded.                           |
| **x (Brand sticker)** | No observed requirement.                                                         | No reward for inclusion in any case.                                         | Possible link to `member` (R11, R15) but untested.                             |
| **y (Coaster)** | No observed requirement.                                                         | No reward for inclusion in any case.                                         | Possible link to `member` (R11, R15) but untested.                             |

---

## Unresolved Cases

1. **Birthday Card (`c`)**:  
   - **Conflict**: R08, R14, R18 confirm `c` is required when `birthday`: true.  
   - **Contradiction**: R01 shows failure when `birthday`: true and `c` was included (reward 0).  
   - **Uncertainty**: Whether `c` is required for `birthday`: true or if its inclusion is optional/incorrect.

2. **Tea (`a`) and Cookies (`b`)**:  
   - **Conflict**: Most sources link `a`/`b` to `first_order`: true.  
   - **Ambiguity**: Some sources (R04, R08) suggest `gift_wrap`: true may also trigger inclusion, but no definitive evidence.

3. **Decorative Ribbon (`e`)**:  
   - **Conflict**: R08, R14, R18 require `e` when `gift_wrap`: true.  
   - **Contradiction**: R01 shows failure when `gift_wrap`: false and `e` was included (reward 0).  
   - **Uncertainty**: Whether `e` is required only when `gift_wrap`: true.

4. **Tasting Sample (`d`)**:  
   - **Conflict**: R11 requires `d` when `first_order` and `member` are true.  
   - **Uncertainty**: No evidence for inclusion under other combinations (e.g., `first_order`: false).

5. **Extra Cushioning Pad (`f`)**:  
   - **Conflict**: R04, R06, R17, R20 require `f` when `courier`: true.  
   - **Contradiction**: R12 failed when `courier`: true but `f` was excluded.  
   - **Uncertainty**: Whether `f` is required for `courier`: true.

---

## Notes

- **Task Success**: Only confirmed when the box contains **exactly one unit of all required items** and **no unneeded items** (e.g., `x`, `y`, `d` unless conditions are met).  
- **Reward Logic**: First successful pack of required items earns +1. First pack of unneeded items earns 0.  
- **Sealing**: Must be called **after** all required items are packed and no unneeded items are present.  

> **Example**:  
> If `first_order`: true, `gift_wrap`: true, and `courier`: false, pack `a`, `b`, `e`, and seal. Exclude `c`, `d`, `f`, `x`, `y`.