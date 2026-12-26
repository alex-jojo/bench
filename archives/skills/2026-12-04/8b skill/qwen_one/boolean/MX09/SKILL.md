

**Skill for Priority Determination:**

**Rule:**  
Evaluate the email in this order:  
1. **P0** if the email reports a service failure (**a** is true) **OR** the sender is an executive (**e** is true).  
2. **P1** if a deadline (**d** is true) is explicitly stated.  
3. **P2** if the sender explicitly requests urgent/immediate action (**f** is true).  
4. **P3** (default) if none of the above conditions are met.  

**Unresolved Alternatives:**  
- Cases where **e** (executive) and **f** (urgent) coexist may require prioritizing **f** over **e** (e.g., H03).  
- Ambiguity in **a** (service failure) when the customer is unaffected but the service is critical.  

**Instance-Specific Guidance:**  
- **P0** is assigned for service failures or executive involvement, even without deadlines.  
- **P1** is triggered by deadlines, regardless of urgency.  
- **P2** overrides **P1** if urgency is explicitly requested.  
- **P3** is the fallback for routine issues with no critical impacts.  

**Example Application:**  
- **H01** (executive sender, no service failure, no deadline): **P0** (via **e**).  
- **H05** (service failure): **P0** (via **a**).  
- **H03** (urgent request): **P2** (via **f**).  
- **H11** (service failure + deadline): **P0** (via **a**).