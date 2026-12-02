

```markdown
# Email Priority Determination Skill

## Skill Overview
The priority is determined by evaluating conditions in a specific order:  
1. **a (Service failure)** → **P0**  
2. **b (Customer's business affected)** → **P1**  
3. **c (No workaround available)** → **P2**  
4. **d (Deadline)** → **P0**  
5. **e (Executive sender)** → **P1**  
6. **f (Urgent request)** → **P2**  
7. **Default** → **P3**  

**Key Rules:**  
- **a** takes precedence over all other conditions (e.g., even if e or f are true).  
- **d** overrides all conditions except **a** (e.g., if a is false, d → P0).  
- **e** and **f** are evaluated only if **a, b, c, d** are false.  
- **e** and **f** are prioritized in the order **e → f**.  

## Instance-Specific Guidance
- **Service failure (a)**: Always assign **P0** if true, overriding other conditions.  
- **Deadline (d)**: Assign **P0** if true, even if **a** is false.  
- **Executive sender (e)**: Assign **P1** if true and **a, b, c, d** are false.  
- **Urgent request (f)**: Assign **P2** if true and **a, b, c, d, e** are false.  
- **No workaround (c)**: Assign **P2** if true and **a, b, d, e, f** are false.  
- **Customer affected (b)**: Assign **P1** if true and **a, c, d, e, f** are false.  

## Unresolved Alternatives
- **Conflict between e and f**: If both are true and **a, b, c, d** are false, the priority is **P1** (e overrides f).  
- **Overlap between d and e**: If **d** is true and **e** is true, **P0** takes precedence.  
- **Default (P3)**: Applied only when **a, b, c, d, e, f** are all false.  

## Example Scenarios
- **H01**: e is true, others false → **P1** (e overrides default).  
- **H04**: d and f true → **P0** (d overrides e/f).  
- **H19**: e and f true → **P1** (e overrides f).  
- **H20**: c true → **P2** (c overrides d/e/f).  

## Final Decision
Use the above structure to evaluate the email. The first true condition in the order **a → b → c → d → e → f** determines the priority. If none are true, default to **P3**.
```