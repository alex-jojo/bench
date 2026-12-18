---
name: multi-select-gb02-r10
description: |
  Gift Packing Skill (Profile-21) with reuse of conditional-item-inclusion
---

## Gift Packing Skill (Profile-21)

### Applicability Rules
- **a (Tea)** and **b (Cookies)**: Always included regardless of attributes.  
- **c (Birthday card)**: Required **if** `birthday` is true (handled by shared skill).  
- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
- **e (Decorative ribbon)**: Not required **if** `gift_wrap` is false (handled by shared skill).  

### Packing Procedure
1. Always include `a` (Tea) and `b` (Cookies) regardless of attributes.  
2. [reuse skill: conditional-item-inclusion | when: gift_wrap or birthday | provides: e/c inclusion]  
3. Include `f` when `courier` is true.  
4. Exclude `e` when `gift_wrap` is false (handled by shared skill).  
5. Do not include `y` (Coaster) unless explicitly required by other rules.  

### Verification
- Confirm `a` and `b` are always included.  
- Verify conditional items (`c`, `e`) are added only when `birthday` or `gift_wrap` is true.  
- Ensure `f` is added only when `courier` is true.  

### Constraints / Guardrails
- Always include `a` and `b` unconditionally.  
- Rely on shared skill for conditional logic (`c`, `e`).  
- Exclude `y` unless additional rules are defined.
