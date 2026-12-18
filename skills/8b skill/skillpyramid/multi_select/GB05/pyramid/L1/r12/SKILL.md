---
name: multi-select-gb05-r12
description: |
  Gift Box Packing Rules with Conditional Item Packing
---

### Gift Box Packing Rules with Conditional Item Packing

#### Applicability Rules
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  *Established by trajectory R12: When `birthday` is true, the card is included in the sealed box.*  
- **Item b (Cookies):** May be required **if** `member` is true or `first_order` is false.  
- **Item a (Tea):** May be required **if** `member` is true or `first_order` is false.  
- **Item e (Decorative ribbon):** May be required **if** `birthday` is true or `gift_wrap` is false.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: evaluating order attributes | provides: conditional item inclusion]  
2. **Pack item c** if `birthday` is true.  
3. **Pack items a, b, e** if `member` is true or `first_order` is false.  
4. **Seal** only when the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items d (Tasting sample), f (Extra cushioning), x (Brand sticker), y (Coaster):** No evidence establishes their inclusion conditions. They may be optional, required under untested rules, or excluded by default.  
- **Item e (Ribbon):** Could be tied to `birthday` (confirmed) or `gift_wrap` (untested).  
- **Items a and b:** Could depend on `member` or `first_order`, but no other examples validate this.  

#### Cited Evidence
- **Trajectory R12:** Confirms `birthday` → item c; includes a, b, e under `member` = true, `first_order` = false.  
- **No contradictions:** No failed attempts in this trajectory rule out the above rules.
