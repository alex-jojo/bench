

**Skill for Email Priority Classification**

**Guidance:**  
Prioritize emails based on the presence of critical issues, urgency, and impact. The priority is determined by evaluating the following conditions in order:  
1. **Service Failure or Business Impact or No Workaround (a OR b OR c)** → **P0**  
2. **Deadline or Executive Sender (d OR e)** → **P1**  
3. **Urgent Request (f)** → **P2**  
4. **Default (No critical factors)** → **P3**

**Unresolved Alternatives:**  
- Conflicts arise when multiple conditions are true (e.g., service failure + deadline). The first true condition takes precedence.  
- Ambiguity in cases where a deadline and an executive sender coexist (e.g., H04).  

**Examples:**  
- **P0 (Urgent):** Service failure (a), customer impact (b), or deadline (d) with no workaround (c).  
- **P1 (High):** Deadline (d) or executive sender (e) without critical service issues.  
- **P2 (Medium):** Urgent request (f) without higher-priority factors.  
- **P3 (Low):** No critical issues, no deadlines, and no urgency.  

**Instance-Specific Notes:**  
- Executive senders (e) and deadlines (d) often drive higher priorities, but service failures (a) override all.  
- Urgent requests (f) are prioritized over deadlines (d) if they appear in the email body.  
- Workarounds (c) and business impact (b) are key differentiators in resolving conflicts.  

**Skill:**  
Evaluate emails by checking for service failure, business impact, or no workaround first. If none, check for deadlines or executive involvement. Urgent requests are secondary, and defaults apply when no critical factors are present. Always prioritize the first true condition in the ordered list.