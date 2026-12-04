---
name: multi-select-gb06-r04
description: |
  Provisional Skill for Gift Box Packing with Conditional Inclusion
---

### Provisional Skill for Gift Box Packing with Conditional Inclusion

#### Applicability Rules
- **Item Inclusion Logic:**  
  Delegates to `[reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: list of required items]` to determine which items to include based on `birthday`, `gift_wrap`, `first_order`, `courier`, and `member` attributes.

- **Packaging Constraints:**  
  Only items identified by `conditional-item-inclusion` should be packed. Including unlisted items (e.g., `a`, `b`) without explicit attribute linkage may cause task failure, as seen in R04.

#### Packing and Sealing Procedure
1. **Evaluate Order Attributes:**  
   - Use `[reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: list of required items]` to determine required items based on current order attributes.

2. **Pack Required Items:**  
   - Use `pack(item)` for each item returned by the conditional inclusion logic (e.g., `pack("c")` if `birthday: true`, `pack("e")` if `gift_wrap: true`).

3. **Seal the Box:**  
   - Call `seal()` only when the box contains **exactly one unit of each required item** and **no other items**.

#### Unresolved Uncertainty
- **Conditional Ambiguities:**  
  - `d` (Tasting sample) and `f` (Extra cushioning pad) may depend on `courier: true` (tentative).  
  - `x` (Brand sticker) and `y` (Coaster) may require `member: true` or `first_order: true` (unconfirmed).  

- **Validation Needs:**  
  - Confirm if `conditional-item-inclusion` accurately captures all attribute-driven inclusion rules for `d`, `x`, and `y` across different order scenarios.

#### Trajectory Reference
- **R04:**  
  - Order attributes: `birthday: true`, `gift_wrap: true`.  
  - Box contents: `["e", "a", "c", "b"]` (failed task).  
  - Inclusion of `a` and `b` likely violated the rule of only packing items identified by `conditional-item-inclusion`.

> **Note:** This skill is provisional. The `conditional-item-inclusion` foundation must be validated across trajectories to ensure alignment with actual packing requirements.
