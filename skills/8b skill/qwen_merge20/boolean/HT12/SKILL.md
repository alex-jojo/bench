

```markdown
## Merged Skill for Hotel Selection

**Priority Order:** Evaluate conditions in sequence: **a → b → c**. If all are false, default to **Qinglan Hotel**.

### Condition a (Meeting before 09:00 on day after check-in):  
- **Mapped to Songting Hotel** (H01, H12, H16, H20).  
- **Conflicting evidence**: H02, H04, H17, H11, H17 indicate Songting may not apply.  
- **Unresolved**: Exact mapping for **a** is inconsistent; further data is needed.  

### Condition b (Train arrival):  
- **Mapped to Songting Hotel** (H03, H15).  
- **Conflicting evidence**: H13 rules out Qinglan Hotel for **b** + **d**.  
- **Unresolved**: If **b** is true, Songting is preferred unless overridden by **d** (arrival after 22:00).  

### Condition c (Three consecutive nights):  
- **Mapped to Songting Hotel** (H19).  
- **Conflicting evidence**: H14 suggests Hechuan Hotel, but feedback rules it out.  
- **Unresolved**: Mapping for **c** is ambiguous.  

### Default (All a, b, c false):  
- **Qinglan Hotel** (H05, H11).  

**Instance-Specific Guidance:**  
1. **Prioritize condition a** if true, but validate against conflicting cases (e.g., H02, H17).  
2. **Train arrivals (b)** typically map to Songting Hotel unless arrival time (**d**) or other conditions override.  
3. **Three-night stays (c)** may map to Songting Hotel, but confirm against feedback (e.g., H14).  
4. Use **Qinglan Hotel** as default only if all conditions fail.  

**Unresolved Alternatives:**  
- Condition **a** could map to Yunbo, Hechuan, or Qinglan in different scenarios.  
- Condition **b** + **d** may require re-evaluating priority rules.  
- Condition **c** requires further validation to confirm Songting Hotel.  
```