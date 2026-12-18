---
name: multi-select-gb02-r05
description: |
  Gift Box Packing Skill with conditional item inclusion and courier-specific rules
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **Items**: Determined by [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion].  
- **Extra cushioning pad (f)**: Required when `courier` is true (observed in R05).  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion]
2. If `courier` is true, pack `f` (Extra cushioning pad).  
3. **Seal** the box after confirming exactly one unit of each required item.  

## Verification
- Confirm that the box contains exactly the items specified by the active attributes (from conditional-item-inclusion) plus `f` when `courier` is true.
- Ensure no unneeded items are included (e.g., `x`, `y`) unless explicitly required by the shared logic.

## Constraints / Guardrails
- Only includes items with confirmed conditions from the shared logic or the courier-specific rule.
- Excludes items with unresolved conditions (e.g., `d`, `e`, `x`, `y`) unless explicitly required by the shared logic.
- The `courier` rule for `f` takes precedence over any conflicting conditions in the shared logic.
