

```markdown
### Decision Procedure

**Priority Order:** Evaluate conditions in the order **a → b → c**. The first true condition determines the hotel. If all three are false, use the default (Qinglan Hotel).

**Condition a (Meeting before 09:00 on the morning after check-in):**  
- **True** → Hotel is **Songting Hotel** (H01, H19), **Qinglan Hotel** (H02, H20), or **Yunbo Hotel** (H05).  
  - **Conflict:** Multiple sources map a to different hotels.  
  - **Instance-Specific Guidance:** If a is true, prioritize **Songting Hotel** (H01) unless overridden by other conditions (e.g., d or e).  

**Condition b (Train arrival):**  
- **True** → Hotel is **Qinglan Hotel** (H10, H17, H20), **Yunbo Hotel** (H11, H13), or **Hechuan Hotel** (H13).  
  - **Conflict:** Multiple sources map b to different hotels.  
  - **Instance-Specific Guidance:** If b is true, prioritize **Qinglan Hotel** (H10, H20) unless overridden by d (arrival after 22:00).  

**Condition c (3+ nights):**  
- **True** → Hotel is **Hechuan Hotel** (H07, H14).  
  - **Conflict:** No other sources explicitly map c to a hotel.  
  - **Instance-Specific Guidance:** If c is true, select **Hechuan Hotel**.  

**Default (All a, b, c false):**  
- **Qinglan Hotel** (H01, H02, H05, H10, H20).  
  - **Conflict:** Default is not explicitly defined in sources, but most examples map to Qinglan.  

**Unresolved Conflicts:**  
- **Condition a** maps to conflicting hotels (Songting, Qinglan, Yunbo).  
- **Condition b** maps to conflicting hotels (Qinglan, Yunbo, Hechuan).  
- **Default** is not explicitly defined but inferred from most examples.  

**Final Rule:**  
- If **a** is true → **Songting Hotel** (H01).  
- If **b** is true → **Qinglan Hotel** (H10, H20).  
- If **c** is true → **Hechuan Hotel** (H07).  
- Default → **Qinglan Hotel**.  
```