---
name: multi-select-gb03-r18
description: |
  Gift Box Packing Skill (Provisional) with conditional item inclusion
---

## Gift Box Packing Skill (Provisional)

### Applicability Rules
- **Item 'a' (Tea)**: Required if `member` is true.  
  *Evidence*: In profile `member: true`, 'a' was included (R18, step 3).  
  *Unresolved*: No evidence for `member: false` cases.

- **Item 'b' (Cookies)**: Required if `first_order` is true.  
  *Evidence*: In profile `first_order: true`, 'b' was included (R18, step 1).  
  *Unresolved*: No evidence for `first_order: false` cases.

- **Item 'd' (Tasting sample)**: Required if `courier` is true.  
  *Evidence*: In profile `courier: true`, 'd' was included (R18, step 2).  
  *Unresolved*: No evidence for `courier: false` cases.

- **Items 'c' (Birthday card), 'x' (Sticker), 'y' (Coaster)**:  
  *Unresolved*: No inclusion in this profile. May depend on other attributes (e.g., `birthday`, `gift_wrap`), but no evidence is available to confirm or rule out conditions.

### Packing & Sealing Procedure
1. **Pack items** based on the above rules (e.g., 'a', 'b', 'd' for `member: true`, `first_order: true`, `courier: true`).  
2. [reuse skill: conditional-include-e-f | when: gift_wrap is true or courier is true | provides: conditional inclusion of e and f]  
3. **Seal** only when the box contains exactly the required items (no extra, no missing).  

### Unresolved Uncertainty
- The absence of `gift_wrap: true` in this profile does not rule out its potential influence on item inclusion (e.g., 'c' or 'e').  
- No evidence exists for interactions between multiple attributes (e.g., `member` and `first_order` together).  
- Other items (e.g., 'y') may have conditions not tested in this trajectory.
