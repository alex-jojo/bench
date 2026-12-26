

### Skill: **Prioritization Based on Service Failure, Work Impact, and Urgency**

**Rule:**  
- **P0**: If the email reports a service failure (a), the customer's work is blocked (b), a workaround is available (c), and a deadline is agreed (d), **OR** the sender is an executive (e) and explicitly requests urgent action (f).  
- **P1**: If the email reports a service failure (a) and a deadline is agreed (d), **OR** the sender explicitly requests urgent action (f) and there is no deadline (d).  
- **P2**: If the customer's work is blocked (b) and a deadline is agreed (d), **OR** a workaround is available (c) and the sender is an executive (e).  
- **Default (P3)**: If none of the above conditions are met.  

**Supporting Trajectory IDs:**  
- **P0**: H07, H11 (service failure + blocked work + workaround + deadline or executive urgency).  
- **P1**: H02 (deadline + urgency), H08 (deadline + urgency).  
- **P2**: H03 (blocked work + urgency), H15 (blocked work + deadline), H17 (blocked work + deadline).  
- **P3**: H01 (no service failure + no deadline + urgency), H05 (service failure + blocked work + no workaround + no deadline).  

**Unresolved Alternatives:**  
- Cases where urgency (f) is requested but no deadline (d) or service failure (a) is present may fall into P1 or P3 depending on additional context (e.g., sender role, workaround availability).  
- The interaction between "workaround availability (c)" and "deadline (d)" remains ambiguous in some cases (e.g., H09, H13).  

**Instance-Specific Guidance:**  
- **Service failure (a) + blocked work (b)** strongly increases priority, especially with a deadline (d) or executive urgency (e).  
- **No workaround (¬c)** and **no deadline (¬d)** typically result in lower priority (P3) unless urgency (f) is explicitly requested.  
- **Executive sender (e)** with urgency (f) may override lower-priority conditions, but this depends on whether service failure or work impact is present.