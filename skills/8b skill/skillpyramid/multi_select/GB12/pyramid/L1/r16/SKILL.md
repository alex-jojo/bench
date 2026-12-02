---
name: multi-select-gb12-r16
description: |
  Gift Box Packing Skill (Provisional) with conditional item inclusion
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
[reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `member`, `first_order`, `birthday`, or `gift_wrap` is true | provides: core item inclusion logic]

- **f (Extra cushioning pad):** Required if `courier` is true.  
  *Evidence:* Packaged in R16 (courier: true).  

## Packing & Sealing Procedure
1. Call `conditional-item-inclusion-based-on-order-attributes` to determine base items based on active attributes.  
2. Pack `f` (Extra cushioning pad) if `courier` is true.  
3. Seal only when the box contains exactly the required items (no extras).  

## Verification
- Confirm the box contains all items from the core skill's logic plus `f` if `courier` is true.  
- Ensure no unneeded items (e.g., `d`, `y`) are included unless explicitly required.  

## Constraints / Guardrails
- Only use the core skill's output as the base item list.  
- `f` is the sole additional item; other items (e.g., `d`, `y`) must be validated by higher-level rules.  
- Do not include `f` unless `courier` is explicitly true.  

## Output
- A list of items from the core skill's logic plus `f` (if `courier` is true).
