---
name: multi-select-gb06-r11
description: |
  Skill: Gift Box Packing Rules with Reuse for Decorative Ribbon
---

### Skill: Gift Box Packing Rules with Reuse for Decorative Ribbon

#### Applicability
- **a (Tea):** Required when `member` is true.  
  - *Evidence:* Packed in R11 (step 5) with reward 1, confirmed as required.  
  - *Unresolved:* Could depend on `first_order` or `courier` (not tested here).  

- **b (Cookies):** Required when `member` is true.  
  - *Evidence:* Packed in R11 (step 2) with reward 1, confirmed as required.  
  - *Unresolved:* Could be required for `courier` (not tested here).  

- **c (Birthday card):** Never required unless `birthday` is true.  
  - *Evidence:* Packed in R11 (step 4) with reward 0 (unneeded). Task failure suggests excess.  
  - *Unresolved:* Could be required for `member` or `courier` (not tested here).  

- **d (Tasting sample):** Never required.  
  - *Evidence:* Not packed in R11.  

- **e (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: evaluating e's inclusion | provides: check gift_wrap status]  
  - *Evidence:* Packed in R11 (step 3) with reward 0 (unneeded). Task failure suggests excess.  

- **f (Extra cushioning pad):** Never required unless `courier` is true.  
  - *Evidence:* Packed in R11 (step 6) with reward 0 (unneeded). Task failure suggests excess.  
  - *Unresolved:* Could depend on `first_order` (not tested here).  

- **x (Brand sticker):** Never required.  
  - *Evidence:* Not packed in R11.  

- **y (Coaster):** Never required unless `gift_wrap` is true.  
  - *Evidence:* Packed in R11 (step 1) with reward 0 (unneeded). Task failure suggests excess.  
  - *Unresolved:* Could be required for `member` (not tested here).  

#### Packing & Sealing Procedure
1. Pack **y** (Coaster) first if `gift_wrap` is true.  
2. Pack **b** (Cookies) next if `member` is true.  
3. [reuse skill: gift-wrap-decorative-ribbon | when: evaluating e's inclusion | provides: check gift_wrap status]  
4. Avoid packing **c**, **f**, **y** unless explicitly required by other attributes (e.g., `birthday`, `courier`).  
5. Seal only when the box contains exactly the required items (no extras).  

#### Unresolved Uncertainty
- The inclusion of **c**, **f**, and **y** depends on attributes not tested in this case (e.g., `birthday`, `courier`).  
- The role of `first_order` and `courier` in requiring items remains untested.  
- The policy may involve interactions between attributes (e.g., `member` + `courier`), but this cannot be confirmed with the single example.  

#### Cited Evidence
- **R11 (step 1–6):** Packed **y**, **b**, **e**, **c**, **a**, **f**; task success was false due to excess items.  
- **Reward logic:** Only **b** and **a** earned rewards (1), indicating they were required. Other items were unneeded.
