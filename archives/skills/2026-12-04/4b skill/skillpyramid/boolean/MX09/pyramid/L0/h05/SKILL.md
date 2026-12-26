---
name: MX-mx09-h05
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email's priority is determined by the first true condition among **a (service failure)**, **b (customer's business affected)**, and **c (no workaround)**. If **a** is true, the priority is **P0**. If **a** is false but **d (deadline)** is true, the priority is **P0** (as deadlines override lower-priority conditions). However, **b** and **c** are not sufficient to override **a**.  

**Tested Possibility:**  
In the given example (H05), **a** is true (service failure), so **P0** is correct. **c** (no workaround) and **d** (deadline) are also true but are subordinated to **a**.  

**Unresolved Alternative:**  
If **a** is false but **d** is true, does the deadline (d) always override other conditions? The example does not provide such a case, so this remains untested.  

**Instance-Specific Guidance:**  
- **Service failure (a)** is the highest priority (P0) if reported.  
- **Deadline (d)** is a tiebreaker only when **a** is false.  
- **Executive (e)** or **urgent request (f)** are not relevant unless **a**, **b**, or **c** are false.  

**Markdown Skill:**  
If the email reports a service failure (**a**), the priority is **P0**. If no service failure is reported but a deadline (**d**) is stated, the priority is **P0**. Otherwise, the priority is **P3** unless other conditions (e.g., executive, urgent request) apply.
