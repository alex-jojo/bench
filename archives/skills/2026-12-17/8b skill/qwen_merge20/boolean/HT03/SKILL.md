

```markdown
## Skill:  
Evaluate conditions in order **a → b → c → d → e → f**. Select the hotel associated with the first true condition. If all are false, use the default.  

### Condition Mapping:  
1. **a = true (meeting before 09:00)** → **Songting Hotel** (confirmed in H09, H15).  
2. **b = true (train arrival)** → **Yunbo Hotel** (confirmed in H02, H04, H13, H20).  
3. **c = true (≥3 consecutive nights)** → **Hechuan Hotel** (implied in H12, H10).  
4. **d = true (arrival after 22:00)** → **Yunbo Hotel** (confirmed in H03, H11).  
5. **e = true (first visit)** → **Qinglan Hotel** (default in H05, H18).  
6. **f = true (≥2 people)** → **Hechuan Hotel** (implied in H16).  
7. **Default** → **Qinglan Hotel** (fallback in H05, H18).  

### Instance-Specific Guidance:  
- **Priority**: a > b > c > d > e > f.  
- **Conflicts**:  
  - **b = true** maps to **Yunbo Hotel** (overriding earlier sources like H01/H08).  
  - **d = true** maps to **Yunbo Hotel** (aligning with H03/H11).  
  - **a = true** maps to **Songting Hotel** (confirmed in H09).  
- **Unresolved**:  
  - **c = true** may map to **Hechuan Hotel** (H12), but requires validation.  
  - **e = true** and **f = true** may map to **Qinglan Hotel** or **Hechuan Hotel**, but this is untested.  

### Skill Merge:  
Use the first true condition in order **a → b → c → d → e → f**.  
- **a = true** → **Songting Hotel**.  
- **b = true** → **Yunbo Hotel**.  
- **c = true** → **Hechuan Hotel**.  
- **d = true** → **Yunbo Hotel**.  
- **e = true** or **f = true** → **Qinglan Hotel** (default).  
- **Default** → **Qinglan Hotel**.  
```