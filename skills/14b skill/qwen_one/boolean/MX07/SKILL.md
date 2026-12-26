

### Reusable Skill for Priority Assignment

**Rule:**  
- **P0** if the sender explicitly requests urgent or immediate action (`f`).  
- **P1** if the customer's business is affected (`b`), no workaround is available (`c`), and a deadline is stated (`d`).  
- **P2** if the sender is an executive (`e`) and none of the above conditions apply.  
- **Default to P3** otherwise.  

**Supporting Examples:**  
- **H03, H13, H17:** `f` is true → **P0**.  
- **H05, H09:** `b`, `c`, and `d` are true → **P1**.  
- **H01, H19:** `e` is true (COO) and no urgent/fatal conditions → **P2** (though H01's correct label was P1, suggesting `e` alone may not always trigger P2; further refinement needed).  
- **H07, H15:** No urgent, no deadline, and `e` is true → **P3** (default).  

**Unresolved Alternatives:**  
- Cases where `e` (executive) is true but the label is P1 (e.g., H01) suggest the rule may require additional conditions (e.g., no deadline or workaround).  
- The role of `a` (service failure) is unclear in the examples, as it does not consistently affect priority.  

**Instance-Specific Guidance:**  
- Prioritize `f` (urgent request) above all other conditions.  
- Use `b`, `c`, and `d` together to trigger **P1**.  
- Reserve **P2** for executive requests (`e`) only when no higher-priority conditions apply.  
- **P3** is the fallback for routine, non-urgent requests.