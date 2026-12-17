

```markdown
## Integrated Decision Procedure for Hotel Selection

### Condition Priority Order
1. **Condition c** (three consecutive nights) → **Hechuan Hotel**
2. **Condition d** (arrival ≥ 22:00) or **Condition b** (train arrival) → **Yunbo Hotel**
3. **Condition a** (meeting before 09:00) → **Yunbo Hotel**
4. **Condition e** (first visit) → **Hechuan Hotel**
5. **Default** (all conditions false) → **Qinglan Hotel**

### Mapping Logic
- **If c is true**: Always select **Hechuan Hotel** (confirmed in H10, H19).
- **If d or b is true**: Select **Yunbo Hotel** (H07, H16, H14). 
- **If a is true**: Select **Yunbo Hotel** (H17, H02, H20). 
- **If e is true**: Select **Hechuan Hotel** (H05).
- **If all conditions (a, b, c) are false**: Select **Qinglan Hotel** (default, H19).

### Conflicts & Resolutions
- **a → Qinglan/Songting/Yunbo**: Prioritize **Yunbo Hotel** due to higher frequency in H17 and H02/H20 (with exceptions resolved via default).
- **b → Qinglan/Yunbo/Hechuan**: Prioritize **Yunbo Hotel** for train arrivals (H07, H16), with **Hechuan** as fallback for first visits (H05).
- **e → Hechuan**: Confirmed in H05, overrides default if e is true.

### Unresolved Alternatives
- **Condition f (group size)**: No direct mapping; assume it does not override other conditions unless explicitly tested.
- **Condition d (arrival time)**: Confirmed for **Yunbo Hotel** when combined with b or as standalone.

### Instance-Specific Guidance
- **Prioritize c (3 nights)** for **Hechuan Hotel**.
- **Use Yunbo Hotel** for train arrivals (b) or late-night check-ins (d).
- **Default to Qinglan Hotel** only if a, b, c are false.
```