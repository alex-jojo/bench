---
name: multi-select-gb06-r16
description: |
  Gift Packing Skill (Provisional) with reuse of gift-wrap-decorative-ribbon for item e
---

## Gift Packing Skill (Provisional)

### Applicability Rules
- **c (Birthday card)**: Required if `birthday` is true.  
  *Evidence*: In R16, `birthday` was true, and the box included `c`.  

### Packing & Sealing Procedure
1. Pack `c` if `birthday` is true.  
2. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: e inclusion]  
3. Seal the box only after confirming all required items are included and no unneeded items are present.  

### Key Constraints
- Including `e` when `gift_wrap` is false results in an incorrect box.  
- A single example (R16) cannot establish an "always" or "never" rule for other items.  

## Verification
- Confirm item `e` is only included when `gift_wrap` is true (via shared skill)  
- Ensure no extra units of `e` are packed  

## Constraints / Guardrails
- Only applies to item `e` (Decorative ribbon) via delegated logic  
- Depends solely on `gift_wrap` attribute (handled by shared skill)  
- Other items (b, d, f, x, y) require separate evaluation
