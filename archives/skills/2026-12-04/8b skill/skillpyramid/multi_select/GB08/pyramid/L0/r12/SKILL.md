---
name: multi-select-gb08-r12
description: |
  Gift Packing Skill (Provisional)
---

```markdown
# Gift Packing Skill (Provisional)

## Applicability Rules
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in R12).  
  *Evidence*: In R12, `gift_wrap` was true, and `e` was included in the sealed box.  
  *Unresolved*: No contradictory examples; this remains a tested possibility.

- **a (Tea)**: Possibly required for `first_order` true.  
  *Evidence*: In R12, `first_order` was true, and `a` was included.  
  *Unresolved*: No other examples to confirm or refute this link.

- **b (Cookies)**: Possibly required for `first_order` true.  
  *Evidence*: In R12, `first_order` was true, and `b` was included.  
  *Unresolved*: No other examples to confirm or refute this link.

## Packing & Sealing Procedure
1. **Pack** items based on the following order (untested heuristic):  
   - Always pack `e` when `gift_wrap` is true.  
   - Consider `a` and `b` for `first_order` true (no strict rule).  
2. **Seal** only when the box contains exactly the required items (no extras).  

## Unresolved Uncertainty
- **Items `a`, `b`, `c`, `d`, `f`, `x`, `y`**: No evidence from R12 to establish inclusion conditions.  
- **Conflicting possibilities**:  
  - `a` and `b` might depend on `first_order`, `member`, or `gift_wrap` (untested).  
  - `c` (Birthday card) could be tied to `birthday` (untested).  
  - `d` (Tasting sample) and `f` (Cushioning) may depend on `courier` or `member` (untested).  

## Cited Evidence
- **R12**: `gift_wrap` = true → `e` included (step 2).  
- **R12**: `first_order` = true → `a` and `b` included (steps 1, 3).  
- **No contradictions**: No failed boxes in R12 differ by one item from the successful outcome.  
``` 

**Note**: This skill is provisional and applies only to the observed conditions in R12. Generalization requires additional trajectories.
