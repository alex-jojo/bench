---
name: multi-select-gb04-r01
description: |
  Gift box packing rules with base gift wrap requirements
---

### Skill: Gift Box Packing Rules with Base Gift Wrap

#### Applicability Rules
- **Base Gift Wrap Items**: Required **if** `gift_wrap` is true.  
  - **Evidence**: Confirmed by the shared atomic skill `gift-wrap-base-items` which mandates `a`, `b`, and `e` for gift wrapping.  
  - **Unresolved**: No conflicting data; this is a delegated core requirement.

- **Item `c` (Birthday card)**: Required **if** `birthday` is true.  
  - **Evidence**: In `R01` (birthday: true), `c` was packed and rewarded (step 1). The final box included `c`, aligning with the birthday attribute.  
  - **Unresolved**: Task success was false, but the inclusion of `c` matches the birthday condition.

- **Item `a` (Tea)**: Required **if** `first_order` is true.  
  - **Evidence**: In `R01` (first_order: true), `a` was packed and rewarded (step 6).  
  - **Unresolved**: No other examples to confirm if `a` is always required for first orders.

- **Item `b` (Cookies)**: Required **if** `first_order` is true.  
  - **Evidence**: In `R01` (first_order: true), `b` was packed and rewarded (step 2).  
  - **Unresolved**: No other examples to confirm if `b` is always required for first orders.

- **Item `y` (Coaster)**: Optional **if** `gift_wrap` is false.  
  - **Evidence**: In `R01` (gift_wrap: false), `y` was packed but not rewarded (step 3). The task failed, suggesting it might be unneeded.  
  - **Unresolved**: Could be a mistake or an untested case. No evidence rules it out definitively.

- **Items `d`, `f`, `x`**: No clear rule.  
  - **Evidence**: In `R01`, `d` (Tasting sample), `f` (Extra cushioning), and `x` (Brand sticker) were packed but not rewarded.  
  - **Unresolved**: No data to determine conditions for these items. Could depend on unobserved attributes or policies.

#### Packing & Sealing Procedure
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]  
2. **Pack `c`** if `birthday` is true.  
3. **Pack `a`** if `first_order` is true.  
4. **Pack `b`** if `first_order` is true.  
5. **Avoid packing `y`** if `gift_wrap` is false (as it was unneeded in `R01`).  
6. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- The task failure in `R01` (task_success: false) suggests missing or incorrect items, but the exact cause is unclear. For example, `e` (Ribbon) might be required for gift wrapping, but `gift_wrap` was false.  
- No evidence confirms whether `a` or `b` are always required for first orders or if other attributes (e.g., `member`, `courier`) influence their inclusion.  
- `y` (Coaster) was packed but unneeded, leaving ambiguity about its role in non-gift-wrap scenarios.  

#### Cited Observations
- `R01`: Steps 1–6 show `c`, `b`, `y`, `f`, `d`, `a` were packed. Task success was false, but rewards for `a`, `b`, and `c` indicate their inclusion aligns with `birthday` and `first_order`.
