---
name: MX-mx02-h15
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The email reports a service failure (a) and includes a deadline (d), but the first condition (a) is prioritized. When a service failure is reported (a = true), the priority is **P0** regardless of other factors like customer impact (b) or deadlines (d). The sender's executive status (e) or explicit urgency (f) do not override a service failure report.  

**Example Trajectory:**  
- **H15:** Service failure (a = true), deadline (d = true), executive (e = true).  
  - **Label:** P0 (correct).  

**Unresolved Alternative:**  
If a service failure is reported but the customer is unaffected (b = false), does the priority still map to P0? The example confirms P0, but other scenarios might require further analysis.  

**Instance-Specific Guidance:**  
- **Prioritize a service failure (a) first** even if the customer is unaffected.  
- **Deadlines (d) and executive status (e)** only apply if a is false.  
- **No workaround (c)** or explicit urgency (f) override a if applicable.  

**Markdown Skill:**  
If the email **reports a service failure (a = true)**, assign **P0**. Otherwise, check for deadlines (d) or executive status (e) to determine priority. Default to **P3** if none apply.
