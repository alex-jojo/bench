---
name: multi-select-gb02-r09
description: |
  Skill: Gift Box Packing Policy for Profile-27 with Conditional Item Inclusion
---

### Skill: Gift Box Packing Policy for Profile-27 with Conditional Item Inclusion

#### Applicability Rules (Based on R09 Trajectory)
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In R09 (`birthday`: true), the card was included in the sealed box.  
- **Item e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  *Evidence:* In R09 (`gift_wrap`: true), the ribbon was included.  
- **Item f (Extra cushioning pad):** Required **if** `gift_wrap` is true.  
  *Evidence:* In R09 (`gift_wrap`: true), the cushioning pad was included.  
- **Item a (Tea) and b (Cookies):** Required **if** `gift_wrap` is true.  
  *Evidence:* In R09 (`gift_wrap`: true), both items were included.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap or birthday or first_order or member | provides: includes e, c, a, b based on attributes]
2. If `gift_wrap` is true, pack `f` (Extra cushioning pad).
3. Seal the box only when it contains exactly the required items (no extras, no omissions).

#### Excluded Possibilities
- **Items d, x, y are not required** in this profile's conditions (`birthday`: true, `gift_wrap`: true).  
- **No evidence** supports requiring `a` or `b` outside `gift_wrap` being true.  

#### Note
This skill delegates conditional item inclusion to the shared skill `conditional-item-inclusion` while retaining the specific requirement for `f` when `gift_wrap` is true.
