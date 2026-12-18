---
name: multi-select-gb11-r18
description: |
  Gift Box Packing Rules with Conditional Item Inclusion using shared logic
---

### Gift Box Packing Rules with Conditional Item Inclusion

#### Applicability Rules
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In trajectory R18, `birthday` was true, and the item was packed (rewarded).  
- **Item f (Extra cushioning pad):** Required **if** `courier` is true.  
  *Evidence:* In trajectory R18, `courier` was true, and the item was packed (rewarded).  
- **Item e (Decorative ribbon):** Not required **if** `gift_wrap` is false.  
  *Evidence:* In trajectory R18, `gift_wrap` was false, and the item was omitted.  

#### Packing and Sealing Procedure
1. **Pack required items** using shared conditional logic:  
   - [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: pack item c]  
   - [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: pack item f]  
   - [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: pack item e]  
2. **Handle uncertain items**:  
   - Item a (Tea) is possibly required **if** `first_order` or `gift_wrap` is true.  
   - Items x (Brand sticker) and y (Coaster) have no defined inclusion rules.  
3. **Seal** only after confirming the box contains **exactly** the required items (no extras, no omissions).  

#### Key Observations
- Trajectory R18’s failure likely stems from **missing required items** (e.g., `a` if it is actually required) or **including unnecessary items** (e.g., `a` if it is not required).  
- The policy may require **additional items** not observed in this single example, such as `x` or `y`, depending on other attributes.  

#### Citation
- Trajectory R18 (steps 1–4): Confirms inclusion of `c`, `f`, and exclusion of `e` under `birthday` = true, `courier` = true, and `gift_wrap` = false. Task failure suggests missing or extra items.
