---
name: multi-select-gb02-r03
description: |
  Gift Box Packing Rules with conditional-item-inclusion reuse
---

### Skill: Gift Box Packing Rules with conditional-item-inclusion reuse

#### Applicability Rules
- **General rule**: Use the conditional-item-inclusion skill to determine required items based on order attributes.  
  *Evidence*: All item inclusion logic is derived from the conditional-item-inclusion skill's attribute-based rules.

#### Packing and Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, member, first_order | provides: conditional item inclusion logic]
2. Seal the box only when it contains exactly the items specified by the reused skill (no extras).  

#### Cited Evidence
- Trajectory R03: `birthday` = true, `gift_wrap` = true, `member` = true.  
- Final box included `c`, `d`, `e`, `a`, `b` but excluded `x` and `y`, leading to task failure.
