---
name: MX-mx05-h11
description: |
  **Skill:**
---

**Skill:**  
If the email reports a service failure (a = true), the priority is **P0**. The presence of a deadline (d) or customer impact (b) does not override this if a is true.  

**Observations:**  
- **H11** confirms that a service failure (a = true) directly triggers **P0**, overriding other factors like deadlines (d = true) or customer impact (b = false).  
- The sender’s request to follow the usual schedule (f = false) and the availability of a workaround (c = false) are irrelevant here since a is true.  

**Untested Possibility:**  
Could a service failure (a) be considered less urgent if the customer is unaffected (b = false)? The example does not address this, so it remains unresolved.  

**Instance-Specific Guidance:**  
- Always prioritize **P0** when a service failure is explicitly reported (a = true), regardless of other factors.  
- If a is false, evaluate deadlines (d) next, then customer impact (b), etc.  

**Unresolved Alternative:**  
The example does not clarify whether a service failure with no customer impact (b = false) still warrants **P0**. This scenario requires further data.
