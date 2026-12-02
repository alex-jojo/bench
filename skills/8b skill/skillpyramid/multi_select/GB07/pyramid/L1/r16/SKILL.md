---
name: multi-select-gb07-r16
description: |
  Gift Box Packing Rules with Conditional Item Inclusion (reused)
---

### Skill: Gift Box Packing Rules with Conditional Item Inclusion (reused)

**Applicability Entries:**
- **c (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* In R16, `birthday` was true, but the final box lacked `c`, leading to `task_success` failure. This rules out `c` being optional when `birthday` is true.  
- **f (Extra cushioning pad):** Required **if** `courier` is true.  
  *Evidence:* R16 included `f` when `courier` was true, and its inclusion was rewarded.  
- **y (Coaster):** **Never** required.  
  *Evidence:* Packing `y` in R16 earned 0 reward, indicating it was unneeded.  
- **a (Tea) and b (Cookies):** **Always** required.  
  *Unresolved Uncertainty:* While `a` and `b` were included in R16 and rewarded, their inclusion was not tied to any observed attributes. This could be an untested possibility (e.g., always required) or dependent on other attributes not recorded here.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]  
2. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]  
3. Pack `a` and `b` always.  
4. Avoid packing `y`.  
5. Seal only when the box contains exactly the required items (no extras).  

**Unresolved Cases:**  
- The inclusion of `a` and `b` may depend on attributes not explicitly tied to the observed order (e.g., `member`, `first_order`, or `gift_wrap`). This remains untested with current data.  
- The absence of `c` in R16 (despite `birthday` being true) suggests a possible error in the packing process, but it does not invalidate the rule that `c` is required when `birthday` is true.  

**Cited Trajectory:** R16 (step 5, final box missing `c` and `task_success` false).
