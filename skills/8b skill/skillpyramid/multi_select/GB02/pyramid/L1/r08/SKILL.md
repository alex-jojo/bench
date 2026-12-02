---
name: multi-select-gb02-r08
description: |
  Gift Packing Skill (Provisional) with Tea & Cookies Base
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Trajectory R08 (step 3) includes "c" when `birthday: true`.  
- **Items a (Tea) and b (Cookies)**: Always required as base items.  
  *Evidence*: Shared operation from `always-pack-tea-and-cookies` skill.

## Packing & Sealing Procedure
1. [reuse skill: always-pack-tea-and-cookies | when: base items required | provides: Tea (a) and Cookies (b)]
2. Pack `c` (Birthday card) if `birthday` is true  
3. Seal the box  

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies) from shared skill
- Verify "c" (Birthday card) is present only when `birthday: true`
- No extraneous items from this skill's execution

## Constraints / Guardrails
- Must execute `always-pack-tea-and-cookies` before conditional operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Requires `birthday` attribute evaluation for step 2
- Must be executed within the 12-call limit
