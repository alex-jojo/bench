

**Decision Policy:**  
If the sender is an executive (e) **and** explicitly requests urgent action (f), assign **P0**.  
If a deadline is stated (d) **and** the customer's business is affected (b), assign **P1**.  
If a service failure is reported (a) **and** no workaround is available (c), assign **P2**.  
Default to **P3** if none of the above conditions are met.  

**Explanation:**  
- **Condition 1 (e AND f → P0):** Executive urgency overrides other factors (MX03-005).  
- **Condition 2 (d AND b → P1):** Deadlines with business impact prioritize P1 (MX03-008).  
- **Condition 3 (a AND c → P2):** Service failures with no workaround justify P2 (MX03-007).  
- **Default (P3):** Covers all other cases (e.g., no deadline, no executive urgency, or minimal impact).  

**Fact Usage:**  
- **e, f** (Condition 1)  
- **d, b** (Condition 2)  
- **a, c** (Condition 3)  
- **All six facts (a–f) used exactly once.**  
- **Labels P0–P3 assigned once each.**  

**Uncertainty:**  
- The interaction between **a AND b AND c** (service failure, business impact, no workaround) is not explicitly tested. If all three are true, the policy would assign **P2** (via Condition 3), but P0 might be justified in such cases. This requires further validation.