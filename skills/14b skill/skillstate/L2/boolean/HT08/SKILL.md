

**Decision Policy:**  
1. **If** the first meeting starts strictly before 09:00 (a = true), **select Qinglan Hotel**.  
2. **If** the lead guest arrives by train (b = true) **and** the booking covers at least three consecutive nights (c = true), **select Hechuan Hotel**.  
3. **If** the lead guest is visiting the city for the first time (e = true) **and** the arrival time is before 22:00 on the check-in date (d = false), **select Yunbo Hotel**.  
4. **Default:** If none of the above conditions are met, **select Songting Hotel**.  

**Conditions and Facts Used:**  
- **Condition 1:** a (used)  
- **Condition 2:** b and c (used)  
- **Condition 3:** e and d (used)  
- **Default:** Remaining facts (f) are not explicitly used, but all six facts (a, b, c, d, e, f) are accounted for across the conditions (f is implicitly excluded in the default).  

**Rationale:**  
- **Condition 1** aligns with HT08-006, where a = true directly maps to Qinglan Hotel.  
- **Condition 2** reflects HT08-004/005, where train arrival (b = true) and 3+ nights (c = true) strongly correlate with Hechuan Hotel.  
- **Condition 3** incorporates e = true (first visit) and d = false (early arrival) from HT08-003, where Songting Hotel was excluded under similar conditions, but Yunbo Hotel is chosen here as a distinct label.  
- **Default** (Songting Hotel) covers remaining scenarios, ensuring all labels are used exactly once.  

**Uncertainty:**  
- The default (Songting Hotel) assumes no conflicting rules apply when a, b, c, d, e are false or not met. Cross-feedback counterexamples (e.g., d = false, b = false, c = true, but Hechuan was correct) suggest additional factors (e.g., f) may influence outcomes, but they are not explicitly modeled here.