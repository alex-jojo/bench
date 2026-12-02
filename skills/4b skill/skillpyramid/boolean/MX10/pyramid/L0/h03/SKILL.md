---
name: MX-mx10-h03
description: |
  The email from the Chief Operating Officer (Yue Lin) reports that the customer's work is blocked (b is true) and no workaround is available (c is true). The sender explicitly asks for immediate action (f is true), but the priority is determined by the first true condition in the ordered sequence of a, b, c. Since **b** (customer's business is affected) is true, the priority is **P2**.
---

The email from the Chief Operating Officer (Yue Lin) reports that the customer's work is blocked (b is true) and no workaround is available (c is true). The sender explicitly asks for immediate action (f is true), but the priority is determined by the first true condition in the ordered sequence of a, b, c. Since **b** (customer's business is affected) is true, the priority is **P2**.

**Skill:**  
If the email reports a customer business impact (b) and no workaround is available (c), prioritize **P2**. If the sender is an executive (e) or explicitly requests urgent action (f), these facts are secondary but do not override the first true condition (b or c). Unresolved alternatives include cases where multiple conditions (e.g., b and c) are true but the first condition (b) determines the priority.  

**Instance-specific guidance:**  
- **b** (customer business affected) and **c** (no workaround) are critical for P2.  
- **e** (executive sender) and **f** (urgent request) are secondary and do not override the first true condition.  
- If **a** (service failure) is true, prioritize **P0**; otherwise, check **b** first.  

**Unresolved alternatives:**  
- Could **d** (deadline) or **e** (executive) override **b** in some contexts, but the conditions are evaluated in strict order.
