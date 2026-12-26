---
name: multi-select-gb05-r10
description: |
  Skill for gift box packing with attribute-driven item inclusion using shared logic
---

### Skill: Gift Box Packing with Attribute Mapping

**Applicability Entries:**
- **a (Tea):** Always required.  
- **b (Cookies):** Always required.  
- **c (Birthday card):** Required if `birthday` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **y (Coaster):** Required if `gift_wrap` is true.  
- **x (Brand sticker):** Required if `member` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  

**Procedure:**  
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `member`, `courier` | provides: conditional item inclusion]  
2. **Pack `a` and `b`** unconditionally as always required items.  
3. **Seal** the box only after confirming all required items are included and no extras are present.  

**Resolved Uncertainty:**  
- **Item `f`:** Confirmed required for `courier` = true (per R03).  
- **Item `y`:** Confirmed not required for `gift_wrap` = false (per R01).  

**Evidence:**  
- **R10 (Trajectory ID R10):** The final box included `e`, `c`, and `y` despite `gift_wrap` being false, leading to a failed task. This confirms `e` and `y` are not required when `gift_wrap` is false.  
- **Rewards:** Only `a` and `b` earned rewards, confirming their mandatory inclusion.  

**Note:** Conditional logic is now delegated to the shared `attribute-to-item-mapping` skill, ensuring consistency with other skills.

### Purpose
Pack gift boxes by conditionally including items based on order attributes using a shared atomic skill.

### When to Use
When determining which items to pack based on `gift_wrap`, `first_order`, `birthday`, `member`, or `courier` attributes.

### Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `e`, `x`, `f`

### Workflow
1. Use `attribute-to-item-mapping` to determine required items based on attributes.
2. Pack `a` and `b` unconditionally.
3. Execute `seal()` only when the box contains exactly the required items.

### Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included.

### Constraints / Guardrails
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false.
- `f` is always required for `courier` = true.

### Output
A sealed box containing exactly the items required by the evaluated attributes, with no extras or omissions.
