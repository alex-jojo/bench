

**Skill for Email Priority Classification:**

**Guidance:**  
Prioritize emails based on urgency and impact, following this order:  
1. **P0 (Urgent):** If the email explicitly requests **urgent/immediate action (f)** or reports a **service failure (a)**.  
2. **P1 (High):** If the **customer's business is affected (b)** or the **sender is an executive (e)**.  
3. **P2 (Medium):** If **no workaround exists (c)**.  
4. **P3 (Low):** If a **deadline is stated (d)**.  
5. **Default:** P3 if none of the above apply.  

**Unresolved Alternatives:**  
- Conflicts arise when both **service failure (a)** and **deadline (d)** exist (e.g., H09). Prioritize **a** over **d** as service failures inherently block operations.  
- **Executive (e)** and **customer impact (b)** may overlap (e.g., H05), but **b** takes precedence as it directly affects business operations.  

**Supporting Trajectories:**  
- H03 (f → P0), H05 (b → P1), H09 (a → P0), H11 (a + b → P0), H13 (f → P0) validate the rule.  
- H02 (c + f → P2) and H06 (c → P2) show **c** overrides **f** if checked earlier.  

**Instance-Specific Notes:**  
- Always check for **urgent requests (f)** first, as they supersede other conditions.  
- **Service failures (a)** and **customer impact (b)** are prioritized over deadlines (d) unless explicitly stated.