

```markdown
## Merged Skill for Hotel Selection

### Evaluation Order
1. **Condition a** (meeting starts before 09:00 on the day after check-in)
2. **Condition b** (train intercity leg)
3. **Condition c** (three consecutive nights)
4. **Condition d** (arrival after 22:00 on check-in date)
5. **Condition e** (first visit)
6. **Condition f** (multiple travelers)

### Condition-to-Hotel Mapping
- **a = true**: 
  - Conflicting evidence: 
    - *Qinglan Hotel* (H02, H10, H17)
    - *Songting Hotel* (H03, H08)
    - *Yunbo Hotel* (H05)
    - *Not Songting Hotel* (H01, H08, H12, H19)
  - **Guidance**: Prioritize `a` first. Avoid *Songting Hotel* based on feedback (H08, H12, H19). Exact mapping remains unresolved.
- **b = true**: 
  - Conflicting evidence: 
    - *Qinglan Hotel* (H10, H17)
    - *Yunbo Hotel* (H11)
  - **Guidance**: If `a` is false, prioritize `b`. Avoid *Yunbo Hotel* if `b` is true (H18).
- **c = true**: 
  - **Hechuan Hotel** (H14, H07)
- **d = true**: 
  - *Qinglan Hotel* (H06, H20)
- **e = true**: 
  - **Hechuan Hotel** (H07)
- **f = true**: 
  - Unresolved; no direct mapping in sources.

### Default (if all conditions are false): 
- **Qinglan Hotel** (H06, H20)

### Unresolved Conflicts
- **Condition a** maps to multiple hotels (Qinglan, Songting, Yunbo) with conflicting evidence.
- **Condition b** maps to Qinglan or Yunbo, but feedback rules out Yunbo in some cases (H18).
- **Condition d** and **default** both suggest Qinglan, but no explicit mapping to other hotels.
- **Condition e** and **c** both map to Hechuan, but evaluation order prioritizes `c` over `e`.

### Instance-Specific Guidance
- **Prioritize `a`** first. If `a` is true, avoid *Songting Hotel* (H08, H12, H19). 
- **If `a` is false**, check `b`. If `b` is true, avoid *Yunbo Hotel* (H18). 
- **If `b` is false**, evaluate `c` (Hechuan Hotel). 
- **If `c` is false**, check `d` (Qinglan Hotel) or `e` (Hechuan Hotel). 
- **Default** to Qinglan Hotel if all conditions are false.
```