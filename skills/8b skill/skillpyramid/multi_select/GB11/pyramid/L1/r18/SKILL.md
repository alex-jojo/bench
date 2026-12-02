---
name: multi-select-gb11-r18
description: |
  Gift box packing rules using conditional item inclusion for birthday and courier
---

### Skill: Gift Box Packing Rules (Birthday & Courier)

**Applicability Rules:**  
- **c (Birthday card):** Required if `birthday` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `courier` | provides: conditional item inclusion]  
2. Seal only when the box contains exactly the required items (no extras).  

**Unresolved Cases:**  
- **a (Tea):** Not addressed in this skill; handled by broader rules.  
- **e (Decorative ribbon):** Absent due to `gift_wrap`: false.  
- **x/y:** No evidence in this skill; inclusion rules remain untested.  

**Citations:**  
- R18: `birthday`: true → `c` included; `courier`: true → `f` included.  
- R18 task_success: false → Final box missing required items (e.g., `e`, `a`, or others).  

**Note:** This skill delegates conditional item inclusion to the canonical `conditional-item-inclusion` skill while retaining task-specific unresolved cases.
