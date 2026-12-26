---
name: multi-select-gb11-r10
description: |
  Skill: Gift Packing for Birthday and Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday and Gift Wrap

**Applicability:**
- **c** (Birthday card): Required when `birthday` is true.
- **e** (Decorative ribbon): Required when `gift_wrap` is true.
- **a**, **b**, **d**: Required when `gift_wrap` is true and `birthday` is true.  
  (Unresolved: No evidence rules out their inclusion under other attribute combinations, e.g., `member` or `first_order`.)

**Packing and Sealing Procedure:**
1. **Pack** items `c` (Birthday card) if `birthday` is true.
2. **Pack** item `e` (Decorative ribbon) if `gift_wrap` is true.
3. **Pack** items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) if both `gift_wrap` and `birthday` are true.
4. **Seal** the box only when it contains exactly one unit of each required item and no others.

**Unresolved Uncertainty:**
- The inclusion of items `a`, `b`, and `d` is not determined by the attributes `member`, `first_order`, or `courier`.  
- No evidence confirms or rules out their inclusion under other attribute combinations (e.g., `member` true).  
- The presence of `member` (true) does not directly correlate with any item in the successful box.

**Evidence:**
- **R10**: Successful box includes `c`, `e`, `a`, `b`, `d` when `birthday` and `gift_wrap` are true.  
- **R10**: No evidence of `a`, `b`, or `d` being required under other attribute conditions (e.g., `member` true).  
- **R10**: Items `f`, `x`, `y` are never packed, consistent with no attribute requiring them.
```
