---
name: multi-select-gb03-r05
description: |
  Skill: Gift Box Packing for Birthday with Gift Wrap
---

### Skill: Gift Box Packing for Birthday with Gift Wrap  
**Applicability Rules:**  
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **d (Tasting sample):** Possibly included when `gift_wrap` is true (uncertain; no conflicting evidence).  
- **a (Tea) and b (Cookies):** Always included in gift boxes (no explicit rule, but observed in this case).  
- **f, x, y:** Not required under the observed conditions (no evidence of inclusion in this profile).  

**Procedure:**  
1. [reuse skill: conditional-include-e-f | when: gift_wrap=true or courier=true | provides: e/f inclusion]  
2. Pack `c` (Birthday card) if `birthday` is true.  
3. Pack `d` (Tasting sample) and `a`/`b` (Tea/Cookies) as default items for gift boxes.  
4. Seal the box after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The role of `first_order` in item inclusion is untested.  
- The necessity of `d` (Tasting sample) for `gift_wrap` remains unconfirmed.  
- Items `f`, `x`, and `y` may have conditions not covered in this example.  

**Evidence:**  
- Trajectory `R05` (steps 1–5) confirms `c`, `e`, `d`, `a`, and `b` are included for `birthday=true`, `gift_wrap=true`, and `first_order=true`.  
- No evidence rules out alternative explanations (e.g., `d` might be optional or tied to other attributes).
