---
name: multi-select-gb01-r02
description: |
  Skill: Gift Box Packing Rules for Profile-21 with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules for Profile-21 with Conditional Item Inclusion

**Applicability Rules:**  
- [reuse skill: conditional-item-inclusion | when: birthday is true | provides: birthday card inclusion]  
- [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: decorative ribbon inclusion]  
- [reuse skill: conditional-item-inclusion | when: courier is true | provides: extra cushioning pad inclusion]  
- **Item `b` (Cookies):** Required **if** `gift_wrap` is false.  
  *Evidence:* Trajectory R02 (step 2) includes `b` when `gift_wrap` is false.  
- **Item `a` (Tea):** Required **if** `member` is false **or** `first_order` is true.  
  *Evidence:* Trajectory R02 (step 4) includes `a` when both `member` is false and `first_order` is true.  

**Packing & Sealing Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: birthday card inclusion]  
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: decorative ribbon inclusion]  
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: extra cushioning pad inclusion]  
4. Pack items `b` (Cookies) **if** `gift_wrap` is false.  
5. Pack item `a` (Tea) **if** `member` is false **or** `first_order` is true.  
6. Seal the box **only** when it contains exactly the required items (no extra, no missing).  

**Unresolved Uncertainty:**  
- **Item `a` (Tea):** Could be required **always** (untested), or only when `member` is false or `first_order` is true.  
- **Items `d`, `x`, `y`:** Not included in this example; their conditions remain undetermined.  
- **Item `b` (Cookies):** Could be required **always** (untested), as `gift_wrap` is false here but no evidence rules out other scenarios.  

**Citations:**  
- Trajectory R02 (steps 1–4) confirms inclusion of `c`, `b`, `f`, and `a` under the given attributes.  
- No conflicting evidence in this single example.  

**Note:** This skill applies only to the observed profile (birthday: true, member: false, first_order: true, gift_wrap: false, courier: true). Alternative rules may exist for other profiles.
