---
name: multi-select-gb09-r05
description: |
  Skill: Gift Box Packing Rules with Reused Courier Cushioning Rule
---

### Skill: Gift Box Packing Rules  

#### Applicability Rules  
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  - *Evidence*: In R05, `birthday` was true, and `c` was packed (rewarded).  
  - *Unresolved*: No conflicting evidence.  
- **Item b (Cookies)**: Required **if** `first_order` is true.  
  - *Evidence*: In R05, `first_order` was true, and `b` was packed (rewarded).  
  - *Unresolved*: No conflicting evidence.  
- **Item f (Extra cushioning pad)**:  
  [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
  - *Evidence*: In R05, `courier` was true, and `f` was packed (rewarded).  
  - *Unresolved*: Could be conditionally required in other profiles.  
- **Item a (Tea)**: Required **if** `courier` is true.  
  - *Evidence*: In R05, `courier` was true, and `a` was packed (rewarded).  
  - *Unresolved*: No conflicting evidence.  
- **Item x (Brand sticker)**: **Never required**.  
  - *Evidence*: In R05, `x` was packed but earned 0 reward, indicating it was unneeded.  
  - *Unresolved*: Could be conditionally required in other profiles (e.g., member status).  
- **Item e (Decorative ribbon)**: **Untested possibility**.  
  - *Evidence*: Not packed in R05, but `gift_wrap` was true.  
  - *Unresolved*: Could be required for `gift_wrap` in some cases.  

#### Packing and Sealing Procedure  
1. Pack **c** if `birthday` is true.  
2. Pack **b** if `first_order` is true.  
3. [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]  
4. Pack **a** if `courier` is true.  
5. Avoid packing **x** unless explicitly required (no rule confirmed).  
6. Seal only when the box contains exactly the required items (no extra or missing units).  

#### Unresolved Uncertainty  
- **Item e (Decorative ribbon)**: Could be required for `gift_wrap` in other profiles, but no evidence in R05.  
- **Item x (Brand sticker)**: Might be conditionally required (e.g., for members), but no evidence in R05.  

#### Cited Observations  
- **R05**: `birthday`/`first_order`/`gift_wrap`/`courier` all true. Final box included `c`, `b`, `f`, `a`, and `x` (task failed).  
- **Reward anomalies**: `x` earned 0 reward, suggesting it was unneeded.
