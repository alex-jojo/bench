---
name: multi-select-gb10-r19
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Reuse
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Reuse

**Applicability Rules:**
- **Item c (Birthday card):** Required **if** `birthday` is true.  
  - *Evidence:* Trajectory R19's order had `birthday: true`, but the final box excluded `c`. The task failed, implying `c` was required but omitted.  
  - *Unresolved:* Could `c` be excluded if `gift_wrap` is false? No direct evidence.  

- **Item e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  - *Evidence:* Trajectory R19's order had `gift_wrap: false`, and `e` was not included.  
  - *Unresolved:* Could `e` be required for `courier` deliveries? No evidence.  

- **Item f (Extra cushioning pad):** Required **if** `courier` is true.  
  - *Evidence:* Trajectory R19's order had `courier: true`, and `f` was included (rewarded).  
  - *Untested:* Could `f` be required for `first_order`? No evidence.  

- **Item a (Tea) and b (Cookies):** Always required.  
  - *Evidence:* Both were included in R19's box (rewarded), and no attribute conflicts.  
  - *Unresolved:* Could they be conditional on `member` or `first_order`? Not tested.  

- **Item y (Coaster):** Not required in this profile.  
  - *Evidence:* Included in R19's box but rewarded 0, suggesting it was unneeded.  
  - *Untested:* Could `y` be required for `gift_wrap` or other profiles? No evidence.  

**Packing & Sealing Procedure:**  
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: `gift_wrap` is true | provides: `a`, `b`, `f`]  
2. If `courier` is true, pack `f` (Extra cushioning pad).  
3. If `birthday` is true, pack `c` (Birthday card).  
4. If `gift_wrap` is true, pack `e` (Decorative ribbon).  
5. Avoid packing `y` (Coaster) unless explicitly required.  
6. Seal only when the box contains exactly the required items.  

**Unresolved Uncertainty:**  
- Whether `a` and `b` are always required or conditional on other attributes.  
- Whether `y` is required for `gift_wrap` or other profiles.  
- Whether `c` is excluded when `gift_wrap` is false.  

**Citations:**  
- Trajectory R19: `birthday: true`, `gift_wrap: false`, `courier: true` → box included `a`, `b`, `f`, but excluded `c` (task failed).  
- Reward for `y` was 0, indicating it was unneeded in this profile.
