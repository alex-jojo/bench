---
name: multi-select-gb09-r18
description: |
  Provisional Skill for Gift Box Packing with Reused Cushioning Logic
---

### Provisional Skill for Gift Box Packing

#### Applicability Rules (Based on R18, a single successful example)
- **Item `a` (Tea):** Included when `birthday` is true, `first_order` is true, and `courier` is true.  
- **Item `b` (Cookies):** Included when `first_order` is true and `courier` is true.  
- **Item `f` (Extra cushioning pad):** [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: automatic packing of item f]
- **Items `c` (Birthday card), `d`, `e`, `x`, `y`:** Not included in this case despite `birthday` being true. No evidence of exclusion rules yet.  

#### Packing and Sealing Procedure
1. Pack `a` (Tea) and `b` (Cookies) if the order has `birthday: true`, `first_order: true`, and `courier: true`.  
2. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: automatic packing of item f]  
3. Seal the box only when these items are present and no others.  

#### Unresolved Uncertainty
- **Untested Possibilities:**  
  - Whether `c` (Birthday card) is required for `birthday: true` (not included in R18).  
  - Whether `gift_wrap` or `member` status affects item inclusion (no data).  
- **Evidence Rules Out:**  
  - No evidence that `d`, `e`, `x`, or `y` are required in this profile.  

#### Notes
- **Single Example Limitation:** R18 cannot confirm *always* or *never* rules.  
- **Alternative Explanations:** The absence of `c` (Birthday card) in R18 might reflect a missing rule or a conditional override (e.g., `gift_wrap: false`).  

Cite: Trajectory `R18` (steps 1–4, outcome `task_success: true`).
