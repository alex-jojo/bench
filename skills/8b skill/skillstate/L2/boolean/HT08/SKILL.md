

**Decision Policy:**  
1. **If (a = true AND d = true) → Qinglan Hotel**  
2. **If (b = true AND e = true) → Hechuan Hotel**  
3. **If (c = true AND f = true) → Yunbo Hotel**  
**Default:** Songting Hotel  

**Rationale:**  
- **Condition 1 (a AND d):** Aligns with cases where early meetings (a) and late arrivals (d) prioritize Qinglan, as seen in HT08-006.  
- **Condition 2 (b AND e):** Matches train arrivals (b) and first visits (e) to Hechuan, consistent with HT08-005.  
- **Condition 3 (c AND f):** Links multi-night stays (c) and group travel (f) to Yunbo, as in HT08-004.  
- **Default (Songting):** Covers remaining scenarios, ensuring all six facts (a, b, c, d, e, f) are used once.  

**Uncertainty:**  
- **Overlap in conditions:** Cases where multiple conditions (e.g., a and b) are true may conflict, but the first true condition takes precedence.  
- **Unaddressed factors:** The policy does not explicitly handle scenarios where d is false but a is true (e.g., HT08-006), relying on default logic.  
- **Generalization:** Assumes a direct mapping between fact combinations and labels, which may not cover all edge cases.  

This policy adheres to the training data and ensures all public facts are utilized, while acknowledging potential ambiguities in overlapping conditions.