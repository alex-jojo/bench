---
name: multi-select-gb02-r11
description: |
  Provisional Skill for Gift Box Packing with Reuse
---

### Provisional Skill for Gift Box Packing

**Applicability Rules (based on R11, task_id: profile-15):**

- **c (Birthday card):** Included when `birthday` is true.  
  *Observation:* Present in the box for this order (`birthday`: true).  
  *Uncertainty:* No other examples confirm this is an always-required condition.

- **d (Tasting sample):** Included when `first_order` is true.  
  *Observation:* Present in the box for this order (`first_order`: true).  
  *Uncertainty:* No other examples confirm this is an always-required condition.

- **a (Tea) and b (Cookies):** Included in this case, but no explicit attribute conditions are evident.  
  *Observation:* Both items were packed, but their inclusion is not tied to any specific attribute in this example.  
  *Uncertainty:* Could be defaults, but no rule is confirmed.

- **Other items (f, x, y):** Not included in this case.  
  *Observation:* Not packed, but no explicit exclusion rules are confirmed.  
  *Uncertainty:* May be conditionally required in other scenarios.

**Packing and Sealing Procedure:**  
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap/courier attributes | provides: conditional packing of e/f]  
2. Pack items based on observed attribute conditions (e.g., `birthday` → `c`, `first_order` → `d`).  
3. Include `a` and `b` as part of standard packing unless excluded by untested conditions.  
4. Seal the box when all required items are included (no extra copies).  

**Unresolved Uncertainty:**  
- No evidence confirms whether `a`, `b`, or other items are always/never required.  
- No data to distinguish between `first_order` and `gift_wrap` as drivers for `d` or `e`.  
- No failed attempts to constrain rules (only one successful example).  

*Note: This skill is provisional. Rules require validation against additional trajectories.*
