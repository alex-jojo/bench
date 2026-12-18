---
name: multi-select-gb10-r18
description: |
  Gift Box Packing Rules with Gift Wrap Standard (reused core gift wrap items)
---

### Provisional Skill: Gift Box Packing Rules with Gift Wrap Standard

#### **Applicability Rules**
- **Item b (Cookies)**: Required when `first_order` is true.  
  - *Evidence*: In R18, `first_order` is true, and `b` was packed (rewarded). No conflicting evidence.  
  - *Unresolved*: Could be required for all orders, but no other trajectories are available to confirm.  

- **Item c (Birthday card)**: **Never required** when `birthday` is false.  
  - *Evidence*: In R18, `birthday` is false, and `c` was not packed. No conflicting evidence.  

- **Items x (Brand sticker) and y (Coaster)**: **Unresolved**.  
  - *Evidence*: Not packed in R18. No trajectory confirms or denies their inclusion.  

---

#### **Packing and Sealing Procedure**
1. **Check** if `gift_wrap` is true.  
2. **[reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: core gift wrap items]**  
3. **Pack** item `b` (Cookies) if `first_order` is true.  
4. **Avoid** `d` (Tasting sample), `e` (Decorative ribbon), and `f` (Extra cushioning pad) unless explicitly required by other attributes (e.g., `birthday`, `courier`).  
5. **Seal** only after confirming all required items are included and no unneeded items are present.  

---

#### **Unresolved Uncertainty**
- **Items d, e, x, y**: No data to determine their inclusion rules.  
- **Item f (Extra cushioning pad)**: Could be required in some profiles, but no evidence confirms or denies its inclusion in this case.  

#### **Cited Evidence**
- **R18**: Task failed with box containing `f`, `b`, `d`, `e`. `c` was omitted, aligning with `birthday` being false.
