

**Skill for Priority Determination:**

**Rule:**  
Priority is **P0** if **any of the following** is true:  
1. **Service failure** (a)  
2. **Customer's business is affected** (b) **and** **no workaround** (c)  
3. **Deadline** (d) **or** **sender is an executive** (e) **or** **urgent request** (f)  

If none of the above, default to **P3**.  

**Instance-Specific Guidance:**  
- **P0** is assigned when:  
  - A service failure exists (e.g., H03, H09).  
  - Customer impact + no workaround (e.g., H03, H17).  
  - Deadline/urgent request from an executive (e.g., H01, H09).  
- **P1** and **P2** are used when conditions are partially met (e.g., H11, H15).  
- **P3** is the default when no critical conditions apply (e.g., H16).  

**Unresolved Alternatives:**  
- Ambiguity in **deadline urgency** (e.g., H04, H10).  
- Conflicts between **executive sender** (e) and **deadline** (d) prioritization.  

**Example Trajectories:**  
- **H01 (P0):** Sender is an executive (e) → P0.  
- **H03 (P0):** Customer blocked + no workaround (b AND c) → P0.  
- **H05 (P2):** Deadline (d) + workaround available → P2.  
- **H07 (P3):** Service failure (a) + no deadline → P3 (conflict resolved by default).  

**Note:** Prioritize **service failure** (a) and **customer impact + no workaround** (b AND c) over other conditions.