

# Hotel Selection Decision Procedure

**Priority Conditions (Evaluated in Order):**

1. **Condition 1**: If the first meeting after check-in starts **strictly before 09:00** (a = true), select **Songting Hotel**.  
   - Supported by: H02, H14, H15  
   - **Exception**: If a = true and other conditions (e.g., b, d) are also true, **Songting Hotel** still takes precedence (H16 invalidates Hechuan in such cases).

2. **Condition 2**: If the booking covers **at least three consecutive nights** (c = true) **and** the arrival is **at or after 22:00 on the check-in date** (d = true), select **Hechuan Hotel**.  
   - Supported by: H10, H11, H13  
   - **Exception**: If d = true and b = true (train arrival), **Hechuan Hotel** is invalid (H20).

3. **Condition 3**: If the lead guest arrives by **train** (b = true) **and** the arrival is **at or after 22:00 on the check-in date** (d = true), select **Yunbo Hotel**.  
   - Supported by: H01  
   - **Exception**: If d = true and c = true (three nights), **Hechuan Hotel** overrides this (H13).

**Default**: If none of the above conditions are true, select **Qinglan Hotel**.

---

### **Instance-Specific Guidance**
- **Prioritize Condition 1** (a = true) over all others.  
- **Condition 2** (c AND d) takes precedence over Condition 3 (b AND d) when both are true.  
- **Avoid Hechuan Hotel** if d = true and b = true (H20).  
- **Avoid Yunbo Hotel** if d = true and c = true (H13).  
- **Songting Hotel** is the fallback for early meetings (a = true) even if other conditions (e.g., c, b) are also true (H16).  

### **Unresolved Alternatives**
- The exact mapping of **c AND f** (three nights + group size) to **Songting Hotel** (H06) is not fully tested against other conditions.  
- The role of **e** (first visit) and **f** (group size) in combinations like **e AND b** or **e AND f** remains unconfirmed.  
- The default behavior (Qinglan Hotel) is only used when all three conditions are false, but no explicit examples confirm this.  

**Final Rule:**  
Evaluate conditions in the order:  
1. **a = true** → **Songting Hotel**  
2. **c AND d = true** → **Hechuan Hotel**  
3. **b AND d = true** → **Yunbo Hotel**  
Default: **Qinglan Hotel** if all are false.