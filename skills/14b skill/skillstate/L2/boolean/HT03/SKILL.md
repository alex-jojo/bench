

**Decision Policy**  
Evaluate the following conditions in order, using the first true condition. If none apply, use the default.  

1. **If (e = true AND b = true)** → **Songting Hotel**  
   *(First visit to the city AND arrival by train)*  

2. **If (c = true AND d = true)** → **Hechuan Hotel**  
   *(Booking covers 3+ nights AND arrival at or after 22:00 on check-in date)*  

3. **If (a = true AND f = true)** → **Yunbo Hotel**  
   *(Meeting starts before 09:00 the day after check-in AND at least two travelers)*  

**Default** → **Qinglan Hotel**  

---

**Explanation of Fact Usage**  
- **Condition 1**: Uses **e** (first visit) and **b** (train).  
- **Condition 2**: Uses **c** (3+ nights) and **d** (arrival after 22:00).  
- **Condition 3**: Uses **a** (early meeting) and **f** (multiple travelers).  
- **Default**: Uses no facts, as all six facts are already assigned to the three conditions.  

**Key Observations from Data**  
- **Songting Hotel** is confirmed when **e** and **b** are true (HT03-007).  
- **Hechuan Hotel** is confirmed when **c** and **d** are true (HT03-005).  
- **Yunbo Hotel** is confirmed when **a** and **f** are true (e.g., HT03-008, where **a = false** but **f = true** might not align, indicating potential uncertainty).  
- **Qinglan Hotel** is the fallback for cases not covered by the above, aligning with HT03-006 (a, b, c true → Qinglan).  

**Uncertainty**  
- **Condition 3** (a AND f → Yunbo) may not fully align with HT03-008, where **a = false** but **Yunbo** is correct. This suggests **a** and **e** might interact more directly, but the data does not clarify this.  
- **Qinglan Hotel** is not explicitly tested in the default case, but it is the only label left for fallback.  

This policy adheres to the constraint of using each fact exactly once across the three conditions.