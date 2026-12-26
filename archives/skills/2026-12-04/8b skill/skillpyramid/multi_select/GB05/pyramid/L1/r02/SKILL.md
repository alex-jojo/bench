---
name: multi-select-gb05-r02
description: |
  Gift Packing Skill for Profile-23 (revised) with delegated attribute-to-item-mapping
---

```markdown
## Gift Packing Skill for Profile-23 (revised)

### Applicability Rules
- **Item inclusion logic**: Delegates to [reuse skill: attribute-to-item-mapping | when: order attributes are evaluated | provides: attribute-driven item inclusion].  
- **Sealing condition**: Only seal when the box contains exactly the items specified by the attribute-to-item-mapping skill.  

### Packing & Sealing Procedure
1. [reuse skill: attribute-to-item-mapping | when: order attributes are evaluated | provides: attribute-driven item inclusion]  
2. Seal the box **only** after confirming the packed items match the output of the attribute-to-item-mapping skill (no extras, no omissions).  

### Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure no unneeded items are included.

### Constraints / Guardrails
- Items are required based on at most two attributes.
- `y` is never required for `gift_wrap` = false (confirmed in R01).
- `f` is always required for `courier` = true (confirmed in R03).
