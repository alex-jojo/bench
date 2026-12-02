---
name: multi-select-gb09-r10
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes
---

### Skill: Gift Box Packing Rules Based on Order Attributes

#### Applicability Rules
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  - **Evidence:** In trajectory R10, `birthday` is true, and the box contains `c`.  
  - **Unresolved:** No conflicting examples; this rule is supported by the single case.  

- **Item e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  - **Evidence:** In trajectory R10, `gift_wrap` is true, and the box contains `e`.  
  - **Unresolved:** No conflicting examples; this rule is supported by the single case.  

- **Item d (Tasting sample):** Required **if** `gift_wrap` is true.  
  - **Evidence:** In trajectory R10, `gift_wrap` is true, and the box contains `d`.  
  - **Unresolved:** No conflicting examples; this rule is supported by the single case.  

- **Item a (Tea) and b (Cookies):** Required **if** `gift_wrap` is true **and** `member` is true.  
  - **Evidence:** In trajectory R10, both `gift_wrap` and `member` are true, and the box contains `a` and `b`.  
  - **Unresolved:** This combination is untested. Alternative explanations (e.g., `gift_wrap` alone) are possible but not ruled out.  

- **Item f (Extra cushioning pad):** [reuse skill: pack-f-if-courier | when: courier is true | provides: pack f]

#### Packing and Sealing Procedure
1. **Pack** items `c`, `e`, and `d` **if** `gift_wrap` is true.  
2. **Pack** items `a` and `b` **if** `gift_wrap` is true **and** `member` is true.  
3. **Pack** `c` **if** `birthday` is true.  
4. **Seal** the box **only** when it contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items a and b:** Their inclusion depends on `gift_wrap` and `member`, but this rule is untested. Other combinations (e.g., `gift_wrap` alone) could also trigger them.  
- **Item y (Coaster):** Not included in R10, but its inclusion or exclusion is not addressed by the current evidence.  

#### Notes
- The single example (R10) supports rules for `c`, `e`, and `d`.  
- `a` and `b` are provisionally tied to `gift_wrap` and `member`, but further testing is required.  
- No evidence rules out alternative explanations for `a` and `b`.
