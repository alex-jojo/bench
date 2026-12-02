

### Skill: **Urgency Based on Sender Role and Explicit Request**

**Rule:**  
Assign **P0** if the sender is an **executive** (e) and **explicitly requests urgent action** (f). Otherwise, check if the email reports a **service failure** (a), the customer’s business is **affected** (b), and **no workaround** is available (c). If all three are true, assign **P1**. If a **deadline** (d) is mentioned, assign **P1**. Otherwise, assign **P2** or **P3** based on remaining factors. Default to **P3** if none apply.

**Supporting Trajectories:**  
- **H03, H11, H19**: Executive (e) + urgent request (f) → P0.  
- **H02, H08**: a + b + c + f (but not e) → P1 (not P0).  
- **H05, H17**: Deadline (d) + urgent (f) → P1.  
- **H13, H09**: a + b + c (no e/f) → P2.  

**Unresolved Alternatives:**  
- Cases with **d** (deadline) but **no e/f** may vary between P1/P2.  
- Service failure (a) without b/c may not trigger P1.  
- Executive (e) without f may still trigger P1/P2 based on other factors.