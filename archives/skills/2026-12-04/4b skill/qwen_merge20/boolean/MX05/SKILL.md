

```markdown
# Email Priority Determination Skill

## Skill Description
The priority of an email is determined by evaluating the following conditions in order of urgency:  
1. **a (Service failure)**: If true, priority is **P0** (most urgent).  
2. **b (Customer's business affected)**: If true, priority is **P1** (high).  
3. **c (No workaround available)**: If true, priority is **P2** (medium).  
4. **d (Deadline)**: If true, priority is **P1** (high).  
5. **e (Executive sender)**: If true, priority is **P2** (medium).  
6. **f (Urgent request)**: If true, priority is **P0** (most urgent).  

**Default**: If none of the above conditions are true, the priority is **P3** (least urgent).  

## Key Conflicts and Resolutions
- **c (No workaround)**: If true, priority is **P2** unless overridden by **d (deadline)** or **e (executive)**.  
- **f (Urgent request)**: If true, priority is **P0**, even if **c** is true.  
- **e (Executive)**: If true, priority is **P2** unless overridden by **f (urgent request)**.  

## Instance-Specific Guidance
1. **Check a first**: Service failure is the highest priority.  
2. **Check b and c next**: If **c** is true, prioritize **P2** unless **d** or **f** are also true.  
3. **Check d and e**: If **d** or **e** are true, prioritize **P1** or **P2** based on context.  
4. **Check f last**: If **f** is true, override all previous conditions to **P0**.  

## Example Evaluation
- **Email with c (no workaround) and d (deadline)**:  
  - **c** is true → **P2**.  
  - **d** is true → **P1**.  
  - **Final priority**: **P1** (d overrides c in this case).  

- **Email with c (no workaround) and f (urgent request)**:  
  - **f** is true → **P0** (overrides c).  

- **Email with a (service failure) and f (urgent request)**:  
  - **a** is true → **P0**.  
  - **f** is true → **P0** (no change).  

## Unresolved Alternatives
- **c (no workaround)** and **d (deadline)**: Ambiguity exists on whether **d** overrides **c**.  
- **e (executive)** and **f (urgent request)**: If both are true, **f** takes precedence.  
- **b (customer affected)** and **c (no workaround)**: **c** is prioritized over **b** unless **d** or **f** are also true.  

## Final Label
**P0** (most urgent) if any of the following are true:  
- Service failure (a)  
- Urgent request (f)  
- Deadline (d) and executive (e)  
- No workaround (c) and urgent request (f)  

**P1** (high) if:  
- Customer affected (b) and no workaround (c)  
- Deadline (d) and customer affected (b)  
- No workaround (c) and deadline (d)  

**P2** (medium) if:  
- No workaround (c)  
- Executive (e)  

**P3** (least urgent) if none of the conditions are true.  
```