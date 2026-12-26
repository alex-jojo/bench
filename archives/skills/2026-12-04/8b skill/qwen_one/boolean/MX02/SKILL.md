

### Skill for Email Priority Assignment

**Instance-Specific Guidance:**  
Prioritize emails based on the presence of service failure (`a`) combined with critical constraints like no workaround (`c`), deadlines (`d`), or urgent requests (`f`). Executives (`e`) and customer impact (`b`) influence lower priorities. Use the following conditions in order:

1. **P0 (Urgent):**  
   `(a AND (c OR d OR f))` → Service failure with no workaround, deadline, or urgent request.  
   *Example: H07, H11, H15.*

2. **P1 (High):**  
   `(b AND c)` → Customer blocked with no workaround.  
   *Example: H03, H06, H13.*

3. **P2 (Medium):**  
   `e` → Sender is an executive.  
   *Example: H01, H05, H19.*

4. **Default (P3):**  
   No conditions met.  

**Unresolved Alternatives:**  
- Ambiguity in cases where `a` is true but no `c`, `d`, or `f` (e.g., H03).  
- Conflicting priorities when `e` (executive) and `b` (customer impact) coexist.  

**Rule:**  
Evaluate conditions in order. If `a` with critical constraints (`c`, `d`, `f`) is true → **P0**. If customer impact (`b`) and no workaround (`c`) → **P1**. If sender is executive (`e`) → **P2**. Otherwise, default to **P3**.  

This skill leverages observed patterns from historical submissions to balance urgency, customer impact, and executive involvement.