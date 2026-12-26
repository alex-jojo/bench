

```markdown
## Skill: Priority Assignment Based on Email Conditions

**Conditions and Priority Mapping:**

1. **Condition 1:** `(e)` → **P0**  
   - **Executive sender (e)** triggers the highest priority, overriding all other conditions.  
   - *Example:* Emails from executives (e.g., COO) are always **P0** regardless of deadlines or urgency.

2. **Condition 2:** `(a OR b OR c)` → **P0**  
   - **Service failure (a), customer impact (b), or no workaround (c)** directly trigger **P0**.  
   - *Example:* A service failure (a) or customer blockage (b) with no workaround (c) warrants **P0**.  
   - *Conflict Resolution:* If both **e** and **a/b/c** are true, **e** takes precedence (Condition 1).

3. **Condition 3:** `(d OR f)` → **P1**  
   - **Deadline (d)** or **urgent request (f)** triggers **P1**.  
   - *Example:* A stated deadline (d) or explicit urgent request (f) elevates priority to **P1**.  
   - *Conflict Resolution:* If **d** and **f** co-occur, **P1** is assigned, as per condition order.

**Default:** **P3**  
- If none of the conditions are met, the email is prioritized as **P3** (least urgent).

---

### **Instance-Specific Guidance**

- **Always prioritize emails from executives (e) as P0** unless explicitly stated otherwise.  
- **Service failures (a), customer impact (b), or no workaround (c)** are critical and trigger **P0**, even without deadlines or urgency.  
- **Deadlines (d)** or **urgent requests (f)** elevate priority to **P1**, overriding **P2** (unless **e** is true).  
- **Avoid defaulting to P3** when deadlines (d) or urgent requests (f) are present, as these require higher attention.  
- **Unresolved Alternatives:**  
  - If **e** and **f** co-occur, **P0** is assigned (Condition 1 overrides Condition 3).  
  - If **a/b/c** and **d/f** co-occur, **P0** is prioritized (Condition 1 or 2 overrides Condition 3).  
  - Conflicts between **d** and **f** (e.g., both true) are resolved by condition order, favoring **P1**.  

**Label:** Use the first true condition in order (e → a/b/c → d/f) to determine priority. Default to **P3** if none apply.
```