

# Decision Procedure for Hotel Selection

**Ordered Conditions & Hotel Mappings:**
1. **Condition a**: If the first meeting starts strictly before 09:00 on the morning after check-in (a = true), **select Qinglan Hotel**.  
   - *Support*: H04, H11, H18 (confirmed in H18 despite other conditions).  
   - *Conflict*: H01, H12, H16, H20 suggest Songting Hotel, but H18 overrides with Qinglan when a is true.  

2. **Condition d**: If arrival occurs at or after 22:00 on the check-in date (d = true), **select Songting Hotel**.  
   - *Support*: H01 (a is true, but d is true and prioritized in H07).  
   - *Conflict*: H18 (a and d true, but a takes precedence per task structure).  

3. **Condition c**: If the booking covers ≥3 consecutive nights (c = true), **select Hechuan Hotel**.  
   - *Support*: H19 (c = true → Hechuan).  
   - *Conflict*: H15 (b AND c → Songting; resolved via condition precedence).  

**Default**: If none of a, d, or c are true, **select Yunbo Hotel**.  
   - *Support*: H05 (default ≠ Hechuan).  

---

**Instance-Specific Guidance:**
- **Prioritize condition a** first. If a is true, **Qinglan Hotel** is selected (even if d or c are also true).  
- **Condition d** (late arrival) and **condition c** (3+ nights) are fallbacks if a is false.  
- **Avoid Hechuan Hotel** when a or d is true (H08, H18).  
- **Default to Yunbo Hotel** only when a, d, and c are all false.  

**Unresolved Conflicts:**
- Inconsistent mappings for a (Qinglan vs. Songting) across sources.  
- H01, H12, H16, H20 suggest a → Songting, but H18 confirms a → Qinglan.  
- Need further data to resolve discrepancies in a's mapping.  

**Example:**  
- **a = true (meeting at 08:30)** → **Qinglan Hotel**.  
- **a = false, d = true (arrival at 23:00)** → **Songting Hotel**.  
- **a = false, d = false, c = true (3+ nights)** → **Hechuan Hotel**.  
- **All false** → **Yunbo Hotel**.