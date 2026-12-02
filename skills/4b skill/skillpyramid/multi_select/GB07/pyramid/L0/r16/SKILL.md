---
name: multi-select-gb07-r16
description: |
  Skill: Gift Packing for Birthday with Courier Delivery
---

```markdown
### Skill: Gift Packing for Birthday with Courier Delivery

**Applicability:**
- **c**: Required if `birthday` is true.
- **f**: Required if `courier` is true.
- **a**, **b**, **e**, **x**, **y**: Not required under these conditions.

**Packing and Sealing Procedure:**
1. **Check order attributes**: If `birthday` is true, include **c** (Birthday card). If `courier` is true, include **f** (Extra cushioning pad).
2. **Pack only required items**: Do not include **a**, **b**, **e**, **x**, or **y** unless explicitly required by other attributes (not applicable here).
3. **Seal** only after confirming the box contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- **a** (Tea) and **b** (Cookies) were packed in R16 but not required. This suggests they may be required under other conditions not specified in this profile (e.g., `gift_wrap` or `first_order`), but no evidence confirms this. 
- **y** (Coaster) was packed but not required, indicating it may be optional under some scenarios.

**Cited Evidence:**
- **R16**: Failed task_success due to missing **c** (Birthday card) despite packing **f** (courier requirement). The box contained **a**, **b**, **f**, **y** but lacked **c**, which is required for `birthday` = true.
```
