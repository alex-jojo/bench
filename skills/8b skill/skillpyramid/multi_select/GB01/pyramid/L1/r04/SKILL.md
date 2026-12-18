---
name: multi-select-gb01-r04
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion

#### Applicability Rules
- **Items a (Tea)** and **b (Cookies)**:  
  - Not required for the given attributes (`birthday` and `gift_wrap`) based on historical evidence.  
  - Omission of required items like `e` (decorative ribbon) invalidates the box, per R04 failure analysis.  

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `courier` are true | provides: conditional inclusion of `c`, `e`, and `f`]  
2. **Seal** only when the box contains **exactly** the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Items d (Tasting sample)**, **x (Brand sticker)**, and **y (Coaster)**:  
  - No evidence confirms their inclusion rules.  
  - Their presence in the box may depend on untested conditions or external workflows.  

#### Notes
- The failure in R04 highlights that omitting `e` (required for `gift_wrap`) invalidates the box, even if other items are included.  
- Items `a` and `b` are excluded per evidence, while `c`, `e`, and `f` are delegated to the shared skill.  
- The shared conditional logic for `c`, `e`, and `f` is now abstracted into a reusable skill to avoid redundancy.
