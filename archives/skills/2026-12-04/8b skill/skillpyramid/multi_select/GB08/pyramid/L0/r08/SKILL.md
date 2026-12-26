---
name: multi-select-gb08-r08
description: |
  Gift Box Packing Skill
---

```markdown
# Gift Box Packing Skill

## Applicability Rules
- **a (Tea)**: Required if `first_order` is true (confirmed by R08: first_order=True, included in successful steps).
- **b (Cookies)**: Required if `gift_wrap` is true (confirmed by R08: gift_wrap=True, included in successful steps).
- **f (Extra cushioning pad)**: Required if `first_order` is true (confirmed by R08: first_order=True, included in successful steps).
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (untested possibility; R08's failed box omitted e despite gift_wrap=True).
- **y (Coaster)**: Never required (evidence from R08: packing y earned 0 reward, indicating it was unneeded).

## Packing & Sealing Procedure
1. Pack `a` if `first_order` is true.
2. Pack `b` if `gift_wrap` is true.
3. Pack `f` if `first_order` is true.
4. Avoid packing `y` (unneeded).
5. Seal only when the box contains exactly the required items (no extras, no omissions).

## Unresolved Uncertainty
- **e (Decorative ribbon)**: The evidence from R08 does not conclusively confirm its inclusion. The failed box omitted e, but this could reflect an error in the attempt rather than a rule. Further testing with identical attributes is needed to resolve this ambiguity.
```
