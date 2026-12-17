

```markdown
## Skill: Priority Determination Based on Email Content

### Priority Rules
1. **P0 (Urgent)**:  
   - **If** the email **reports a service failure (a)**, prioritize **P0**.  
   - **If** the email includes a **deadline (d)** and **no service failure (a)**, prioritize **P1**.  
   - **If** the customer's business is **affected (b)** or **no workaround exists (c)**, and **no service failure (a)** and **no deadline (d)**, prioritize **P2**.  
   - **If** the sender is an **executive (e)** or explicitly requests **urgent action (f)**, and **no service failure (a)**, **no deadline (d)**, **no customer impact (b)**, and **no no workaround (c)**, prioritize **P2**.  
   - **Default**: If none of the above apply, assign **P3**.

### Key Considerations
- **Service failure (a)** always takes precedence over deadlines (d), customer impact (b), or workarounds (c).  
- **Deadlines (d)** trigger **P1** unless a service failure (a) is present.  
- **Customer impact (b)** or **no workaround (c)** trigger **P2** if service failure (a) and deadlines (d) are absent.  
- **Executive status (e)** or **urgent request (f)** trigger **P2** only if all higher-priority conditions (a, d, b, c) are false.  
- **Unresolved Conflicts**:  
  - If a deadline (d) and urgent request (f) coexist, **d** (deadline) takes precedence.  
  - If service failure (a) and customer impact (b) coexist, **a** (service failure) determines priority.  
  - Executive status (e) does not override service failure (a) or deadline (d) unless explicitly stated in policy.  

### Example Scenarios
- **Service failure (a)** → **P0**.  
- **Deadline (d)** without service failure (a) → **P1**.  
- **Customer impact (b)** or **no workaround (c)** without a, d → **P2**.  
- **Executive (e)** or **urgent request (f)** without a, d, b, c → **P2**.  
- **No a, b, c, d, e, f** → **P3**.  

### Instance-Specific Guidance
- Always evaluate **a** first, as it is the highest priority.  
- **Deadlines (d)** and **urgent requests (f)** are secondary to service failures (a) but override lower-priority conditions.  
- **Executive status (e)** and **customer impact (b)** are tied to **P2** unless higher-priority conditions are met.  
- **Avoid assumptions**: Confirm all conditions explicitly stated in the email.  
```