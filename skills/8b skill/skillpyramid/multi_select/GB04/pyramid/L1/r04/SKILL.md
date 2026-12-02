---
name: multi-select-gb04-r04
description: |
  Gift Packing Skill with Attribute-Driven Item Inclusion
---

## Gift Packing Skill with Attribute-Driven Item Inclusion

### Applicability Rules
- **Items a, b, c, d, e, f, y:** Included based on conditional logic from shared skill
- **Other items:** Not applicable

### Packing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: required items list]
2. For each item in the returned list:
   - Execute `pack(item)` to add to the box
3. Seal the box once all required items are included

### Verification
- Confirm items are included exactly when the shared skill's conditions are met
- Ensure no items are included when conditions are false

### Constraints / Guardrails
- Relies entirely on the shared skill's attribute-based logic
- Does not handle packing or sealing operations directly
- Only applies to items a, b, c, d, e, f, y
