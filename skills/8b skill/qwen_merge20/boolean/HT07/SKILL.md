

```markdown
## Decision Procedure

**Priority Order:**  
1. **Condition `a` (meeting before 09:00 on the day after check-in)**  
   - **Select "Songting Hotel"** if true.  
   - *Supported by H05, H08, H13 (3 instances), where `a` was true and "Songting Hotel" was correct.*  
   - *Conflicting instances (H17, H19) suggest "Hechuan Hotel" for `a`, but these may involve additional untested factors.*  

2. **Condition `b` (train arrival)**  
   - **Select "Hechuan Hotel"** if true.  
   - *Supported by H14 (train arrival → "Hechuan Hotel") and H11 (train arrival rules out "Songting Hotel").*  
   - *H06 (train arrival → "Songting Hotel") is inconsistent but likely an outlier.*  

3. **Condition `c` (three consecutive nights)**  
   - **Select "Yunbo Hotel"** if true.  
   - *Supported by H07, H15 (3 instances), where `c` was true and "Yunbo Hotel" was correct.*  
   - *H16 (three nights → "Hechuan Hotel" invalid) confirms "Yunbo Hotel" as the correct mapping.*  

4. **Default (all three conditions false)**  
   - **Select "Qinglan Hotel"**.  
   - *Confirmed by H01 (all conditions false → "Qinglan Hotel").*  

**Unresolved Alternatives:**  
- **Condition `a`** may map to "Hechuan Hotel" in specific scenarios (e.g., H17, H19), but no consistent rule exists.  
- **Condition `b`** could map to "Songting Hotel" (H06), but H11 explicitly rules this out.  
- **Condition `d` (arrival after 22:00)** and others (e, f) are not part of the three conditions and do not override the priority order.  

**Guidance:**  
- Always evaluate `a` first. If true, use "Songting Hotel" unless conflicting evidence (e.g., H17, H19) suggests otherwise.  
- If `a` is false, check `b` next. If true, use "Hechuan Hotel."  
- If both `a` and `b` are false, check `c`. If true, use "Yunbo Hotel."  
- If all three are false, default to "Qinglan Hotel."  
- Avoid "Songting Hotel" when `b` is true (H11) or `a` is true but conflicting evidence exists.  
```