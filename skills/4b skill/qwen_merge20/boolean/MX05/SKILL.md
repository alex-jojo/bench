

**Skill:**  
If the email reports a **service failure (a)**, assign **P0**. If **(b OR c)** (customer impact or no workaround) is true, assign **P1**. If a **deadline (d)** is stated, assign **P2**. If none of the above, default to **P3**. However, if the sender **explicitly requests urgent action (f)**, override the default and assign **P0**. If the sender is an **executive (e)**, prioritize **P0** if no other condition is met.  

**Instance-Specific Guidance:**  
- **a (service failure)** always triggers **P0**, overriding other factors.  
- **(b OR c)** (customer impact or no workaround) triggers **P1** unless **a** is true.  
- **d (deadline)** triggers **P2** if no higher-priority condition is met.  
- **f (urgent request)** overrides all conditions, forcing **P0**.  
- **e (executive)** may elevate priority but only if no higher-priority condition is true.  

**Unresolved Alternative:**  
- **f (urgent request)** and **e (executive)** may conflict in scenarios where multiple conditions are true. For example, if **a** is false, **f** and **e** both apply, but **f** takes precedence.  
- The mapping of **d (deadline)** to **P2** may vary if the deadline is tied to critical operations or customer impact.  

**Markdown Skill:**  
```markdown  
If **a (service failure)** is true → **P0**.  
If **(b OR c)** is true and **a** is false → **P1**.  
If **d (deadline)** is true and **a** and **(b OR c)** are false → **P2**.  
If none of the above → **P3**.  
If **f (urgent request)** is true → **P0**.  
If **e (executive)** is true and no higher-priority condition is met → **P0**.  
```