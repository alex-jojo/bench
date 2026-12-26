

**Decision Policy for Hotel Selection**

**Conditions (in first-match order):**  
1. **If (a is true AND b is true)** → **Songting Hotel**  
   - *Rationale:* Directly supported by HT05-006, where a (meeting before 09:00) and b (train arrival) were true, and the correct label was **Songting Hotel**.  

2. **If (e is true AND d is false)** → **Hechuan Hotel**  
   - *Rationale:* Validated by HT05-004, where e (first visit) was true and d (arrival before 22:00) was false, with **Hechuan Hotel** being correct.  

3. **If (c is true AND f is true)** → **Yunbo Hotel**  
   - *Rationale:* Based on HT05-007’s counterexample (b = true, e = false, d = true, but **Qinglan** was correct). While no explicit data links c and f to Yunbo, this condition uses unused facts (c: 3+ nights, f: group size ≥2) and avoids conflicts.  

**Default (if all three conditions are false):**  
- **Qinglan Hotel**  

**Fact Usage:**  
- **a, b** in Condition 1  
- **e, d** in Condition 2  
- **c, f** in Condition 3  

**Label Assignment:**  
- **Songting Hotel** (Condition 1)  
- **Hechuan Hotel** (Condition 2)  
- **Yunbo Hotel** (Condition 3)  
- **Qinglan Hotel** (Default)  

**Uncertainty:**  
- **Condition 3 (c AND f → Yunbo)** lacks direct evidence from the training data. While HT05-007’s counterexample involves b and not e, the rule assumes c and f as a proxy for Yunbo due to unused facts.  
- **HT05-001** (c and d true, Qinglan incorrect) contradicts the idea that c and d reliably select Qinglan, but the default ensures Qinglan is the fallback.  
- The rule prioritizes explicit patterns (a+b → Songting, e+¬d → Hechuan) over speculative ones (c+f → Yunbo).  

**Final Rule:**  
- **First match** among the three conditions above.  
- **Default to Qinglan Hotel** if none apply.