

```markdown
# Email Priority Determination Skill

## Priority Rules
1. **Service Failure (a)**: If true → **P0**  
2. **Customer Affected (b)**: If true → **P1**  
3. **No Workaround (c)**: If true → **P2**  
4. **Deadline (d)**: If true → **P0**  
5. **Executive (e)**: If true → **P0**  
6. **Urgent Request (f)**: If true → **P0**  
7. **Default (all false)**: **P3**

## Condition Order
Evaluate conditions in this sequence:  
`a → b → c → d → e → f`.  
The **first true condition** determines the priority.  

## Key Conflicts and Resolutions
- **Executive (e)**: Overrides other conditions if true (e.g., e → P0, even if a, b, c are false).  
- **Deadline (d)**: Overrides earlier conditions if true (e.g., d → P0, even if a, b, c are true).  
- **Urgent Request (f)**: Overrides earlier conditions if true (e.g., f → P0, even if a, b, c are true).  
- **No Workaround (c)**: Defaults to P2 unless overridden by d, e, or f.  

## Example Scenarios
- **a = true, b = false, c = false, d = false, e = false, f = false** → **P0** (a is first true)  
- **a = false, b = true, c = false, d = false, e = false, f = false** → **P1** (b is first true)  
- **a = false, b = false, c = true, d = false, e = false, f = false** → **P2** (c is first true)  
- **a = false, b = false, c = false, d = true, e = false, f = false** → **P0** (d is first true)  
- **a = false, b = false, c = false, d = false, e = true, f = false** → **P0** (e is first true)  
- **a = false, b = false, c = false, d = false, e = false, f = true** → **P0** (f is first true)  
- **All false** → **P3**  

## Notes
- **Deadline (d)** and **executive (e)** are highest priority in the default (d → e → f).  
- **Urgent request (f)** is only relevant if a, b, c, d, e are false.  
- **No workaround (c)** is P2 unless overridden by d, e, or f.  
- **Customer impact (b)** is P1 unless overridden by a, c, d, e, or f.  
- **Service failure (a)** is P0 unless overridden by b, c, d, e, or f.  

## Final Skill
If the email meets **a (service failure)** → **P0**.  
If **a** is false but **b (customer affected)** → **P1**.  
If **a** and **b** are false but **c (no workaround)** → **P2**.  
If **a, b, c** are false:  
- **d (deadline)** → **P0**  
- **e (executive)** → **P0**  
- **f (urgent request)** → **P0**  
- **All false** → **P3**  
```