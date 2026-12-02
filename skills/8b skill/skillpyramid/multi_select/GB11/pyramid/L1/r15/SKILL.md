---
name: multi-select-gb11-r15
description: |
  Skill for packing gift boxes with conditional item inclusion based on order attributes
---

### Skill: Gift Box Packing for Profile-25 with Conditional Item Inclusion  
**Applicability Rules**  
- **Item c (Birthday card):** Required if `birthday` is true.  
- **Item e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **Items b (Cookies), a (Tea):** Conditionally included based on `gift_wrap` (untested, per original trajectory).  
- **Items d, f, x, y:** Not included in this case; no rule established.  

**Procedure**  
1. [reuse skill: conditional-item-inclusion | when: `birthday` or `gift_wrap` is true | provides: conditional item inclusion]  
2. Seal when the box contains exactly the required items.  

**Unresolved Uncertainty**  
- The inclusion of `b` (Cookies) and `a` (Tea) under `gift_wrap` remains unconfirmed by other trajectories.  
- Items `d`, `f`, `x`, and `y` are not included in this case, but their conditions remain unresolved.  

**Evidence**  
- **Trajectory R15:** Successful box contains `b`, `e`, `a`, and `c` when `birthday` and `gift_wrap` are true.  
- **Constraints:** No failed attempts in this trajectory to compare against.  

**Note:** This skill delegates conditional item inclusion to the shared skill while retaining context-specific uncertainty about `b` and `a` under `gift_wrap`.
