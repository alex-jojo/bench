---
name: MX-mx03-h19
description: |
  **Skill:**
---

**Skill:**  
If the email contains a deadline (d), the sender is an executive (e), or explicitly asks for urgent action (f), prioritize as **P0**. If none of these are true, check for service failure (a), customer impact (b), or no workaround (c). If none of these are true, default to **P3**.

**Instance-Specific Guidance:**  
- **Deadline (d):** Explicitly stated deadlines (e.g., "must be completed by 09:00 on November 10") trigger **P0**.  
- **Executive sender (e):** High-level executives (e.g., COO) increase urgency, but only if combined with a deadline or urgent request.  
- **Urgent request (f):** Direct calls for immediate action ("act immediately") override other factors, but only if combined with a deadline or executive status.  

**Unresolved Alternatives:**  
- If a deadline is near but not explicitly stated, does it still qualify as **P0**?  
- Does the absence of a deadline but presence of an executive or urgent request still warrant **P0**?  

**Example Trajectory:**  
- **H19:** Deadline (d), executive (e), urgent request (f) → **P0** (confirmed correct).
