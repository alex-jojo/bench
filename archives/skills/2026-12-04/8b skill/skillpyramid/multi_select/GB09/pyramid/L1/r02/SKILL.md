---
name: multi-select-gb09-r02
description: |
  Skill: Gift Box Packing Rules for Profile-06 with Courier Handling
---

### Skill: Gift Box Packing Rules for Profile-06 with Courier Handling

**Applicability Rules:**
- **Item d (Tasting sample):** Required if `first_order` is true.  
  *Evidence:* In R02, `first_order` was true, and d was included in the sealed box.  
  *Unresolved:* No other examples confirm or refute this rule.  
- **Item a (Tea) and b (Cookies):** May be required if `member` is true.  
  *Evidence:* In R02, `member` was true, and a/b were included.  
  *Unresolved:* This is an untested hypothesis; other profiles may vary.  
- **Item c (Birthday card):** Never required if `birthday` is false.  
  *Evidence:* In R02, `birthday` was false, and c was excluded.  
- **Item e (Decorative ribbon), x (Brand sticker), y (Coaster):** Not required in this profile.  
  *Evidence:* In R02, these items were not included in the sealed box.  
  *Unresolved:* Could depend on other attributes not observed here (e.g., `gift_wrap`).  

**Procedure:**  
1. Pack **d** if `first_order` is true.  
2. Pack **a** and **b** if `member` is true.  
3. Skip **c** if `birthday` is false.  
4. Avoid **e**, **x**, and **y** unless additional attributes (e.g., `gift_wrap`) are true.  
5. [reuse skill: pack-f-if-courier | when: `courier` is true | provides: pack f]  
6. Seal when the box contains exactly the required items.  

**Unresolved Uncertainty:**  
- The inclusion of **a** and **b** depends on `member` being true, but this rule lacks validation from other trajectories.  
- Items like **e**, **x**, and **y** may have conditions tied to `gift_wrap`, which were not tested in this profile.  

**Cited Observations:**  
- R02: `first_order` (true), `member` (true), `birthday` (false), `gift_wrap` (false), `courier` (false).  
- Sealed box contained **d**, **a**, **b**.
