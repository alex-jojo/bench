---
name: multi-select-gb04-r03
description: |
  Skill: Gift Box Packing Rules with Base Gift Wrap Reuse
---

### Skill: Gift Box Packing Rules

**Applicability Entries:**
- **a (Tea):** Required if `member` is true.  
- **b (Cookies):** Required if `member` is true.  
- **c (Birthday card):** Required if `birthday` is true.  
- **d (Tasting sample):** Not required when `gift_wrap` is false.  
- **e (Decorative ribbon):** Not required when `gift_wrap` is false.  
- **f (Extra cushioning pad):** Not required when `gift_wrap` is false.  
- **y (Coaster):** Not required when `gift_wrap` is false.  

**Packing and Sealing Procedure:**  
1. [reuse skill: gift-wrap-base-items | when: gift_wrap is true | provides: base gift wrap items]  
2. Pack **a** and **b** if `member` is true.  
3. Pack **c** if `birthday` is true.  
4. Avoid packing **d**, **e**, **f**, or **y** unless other conditions (e.g., `gift_wrap`) explicitly require them.  
5. Seal the box only after confirming it contains exactly the required items (no extra units).  

**Unresolved Uncertainty:**  
- The inclusion of **c** (Birthday card) when `birthday` is true remains untested in this example. The recorded attempt omitted **c**, leading to task failure, but this could reflect an error in the process rather than a rule.  
- The presence of **d**, **e**, **f**, and **y** in the box (despite zero rewards) suggests they were not required under the given attributes, but alternative explanations (e.g., misinterpretation of policies) cannot be ruled out.  

**Cited Evidence:**  
- Trajectory `R03` shows `birthday` and `member` as true, but **c** was omitted, resulting in a failed task.  
- Rewards for **d**, **e**, **f**, and **y** were zero, indicating they were not required under the given attributes.
