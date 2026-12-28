

The decision policy is structured to use each of the six public facts (a, b, c, d, e, f) exactly once across three conditions, with each condition evaluating a logical combination of two facts. The labels are assigned to ensure each of the four allowed hotels is used once, with the default applying when all three conditions are false. The conditions are evaluated in order, and the first true condition determines the label.

**Decision Policy:**  
1. **If (a OR b) is true**, then the hotel is **Yunbo Hotel**.  
2. **If (c OR d) is true**, then the hotel is **Hechuan Hotel**.  
3. **If (e OR f) is true**, then the hotel is **Qinglan Hotel**.  
4. **Default**: **Songting Hotel**.  

**Rationale:**  
- **Condition 1** (a OR b): Uses facts a (meeting time) and b (train arrival). If either is true, Yunbo Hotel is selected. This aligns with the example where a train arrival (b) leads to Qinglan Hotel, but the policy here prioritizes Yunbo for a or b.  
- **Condition 2** (c OR d): Uses facts c (three nights) and d (arrival after 22:00). If either is true, Hechuan Hotel is selected. This matches the example where c or d is true (e.g., three nights or late arrival).  
- **Condition 3** (e OR f): Uses facts e (first visit) and f (multiple travelers). If either is true, Qinglan Hotel is selected. This aligns with the example where e (first visit) is true.  
- **Default**: Songting Hotel is used when all three conditions are false.  

**Uncertainty:**  
- The policy assumes that (a OR b) and (c OR d) are sufficient to override other conditions, but conflicts in training data (e.g., HT09-005) may require further validation.  
- The default (Songting Hotel) is not explicitly confirmed in training examples, but it is the only remaining label.  

This policy adheres to the constraints of using each fact once and assigning each label exactly once.