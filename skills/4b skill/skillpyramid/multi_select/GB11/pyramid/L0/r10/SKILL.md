---
name: multi-select-gb11-r10
description: |
  Skill: Gift Packing for Birthday and Gift Wrap
---

```markdown
### Skill: Gift Packing for Birthday and Gift Wrap

**Applicability:**
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **a (Tea), b (Cookies), d (Tasting sample):** Uncertain. Not directly tied to the attributes in this trajectory. May be included for other unspecified reasons (e.g., gift content).  

**Packing and Sealing Procedure:**
1. **Pack** items `c` and `e` based on `birthday` and `gift_wrap` attributes.  
2. **Pack** additional items (`a`, `b`, `d`) if they are part of the gift, but these are not explicitly required by the attributes in this case.  
3. **Seal** the box only after all required items are packed (no extra items).  

**Unresolved Uncertainty:**
- Items `a`, `b`, and `d` are included in the successful box but not explicitly tied to the attributes (`birthday`, `gift_wrap`). Their inclusion may depend on other factors not specified in the policy or may be context-dependent.  

**Citation:**
- Trajectory `R10` (step 6): Sealed box contains `b`, `d`, `a`, `e`, `c` under `birthday: true`, `gift_wrap: true`.  
- No other trajectories provide conflicting evidence for `a`, `b`, or `d`.  
```
