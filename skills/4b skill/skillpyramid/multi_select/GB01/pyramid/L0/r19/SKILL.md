---
name: multi-select-gb01-r19
description: |
  Skill: Birthday Gift Packing Policy
---

```markdown
### Skill: Birthday Gift Packing Policy

**Applicability:**
- **c** (Birthday card): Required when `birthday` is true.  
- **a** (Tea): Required when `birthday` is true.  
- **b** (Cookies): Required when `birthday` is true.  
- **f** (Extra cushioning pad): Required when `birthday` is true.  
- **x** (Brand sticker): Not required when `member` is true (untested possibility).  
- **d** (Tasting sample), **e** (Decorative ribbon), **y** (Coaster): Never required (evidence rules out).  

**Packing and Sealing Procedure:**  
1. **Pack** items `a`, `b`, `c`, and `f` when `birthday` is true.  
2. **Seal** the box only after confirming exactly one unit of each required item is present.  

**Unresolved Uncertainty:**  
- The inclusion of `a`, `b`, and `f` may depend on `birthday` alone, but other attributes (e.g., `member`, `first_order`) could also influence them.  
- The absence of `x` in the box when `member` is true suggests `x` is not required in this case, but further evidence is needed to confirm this rule.  

**Evidence from R19:**  
- The successful attempt (R19) packed `a`, `b`, `c`, and `f` when `birthday` was true, confirming these items are required under this condition.  
- The absence of `x` in the sealed box, despite `member` being true, rules out `x` being required in this scenario.  
- The sealed box contained exactly four items, aligning with the policy of including only required items.  
```
