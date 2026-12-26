---
name: multi-select-gb02-r11
description: |
  Provisional Gift-Packing Skill
---

### Provisional Gift-Packing Skill  
**Applicability Rules (based on R11):**  
- **`c` (Birthday card):** Required when `birthday` is true.  
- **`e` (Decorative ribbon):** Required when `gift_wrap` is true.  
- **`d` (Tasting sample):** Required when `first_order` is true.  
- **`a` (Tea) and `b` (Cookies):** Included as standard items in gift boxes (no explicit condition identified).  
- **`f`, `x`, `y`:** Not required under this profile (no evidence of inclusion).  

**Packing Procedure:**  
1. Pack one unit each of `d`, `a`, `c`, `b`, and `e` in any order.  
2. Seal the box when all required items are included.  

**Unresolved Uncertainty:**  
- No evidence rules out additional items (e.g., `f` for courier delivery) or alternative combinations.  
- `first_order` and `member` status may interact with other conditions (not tested here).  

**Cited Trajectory:** R11 (task_success: true, box: `["d","a","c","b","e"]`).  

> Note: These rules are provisional. A single example cannot confirm exclusivity or universal applicability.
