---
name: priority-service-failure-business-impact
description: |
  Determines email priority based on service failure, business impact, workaround availability, deadlines, executives, and urgent requests.
---

## Skill: Priority Determination for Service Failures and Business Impact

**Purpose**  
Assigns priority (P0-P3) to emails based on service failure, business impact, workaround availability, deadlines, executive senders, and urgent requests.

**When to Use**  
- When evaluating email priority according to organizational policies  
- When a service failure (a), business impact (b), or no workaround (c) is reported  
- When a deadline (d) or executive sender (e) is present  
- When an urgent request (f) is explicitly stated  

**Inputs / Expected Context**  
- Email content reporting service failure, business impact, or no workaround  
- Presence of a stated deadline (d)  
- Sender's role (executive, e)  
- Explicit urgent request (f)  

**Workflow**  
1. **Check for highest-priority conditions**:  
   - If **(a AND b AND d)** is true → **P0** (Service failure, business impact, and deadline)  
   - If **(a OR b OR c)** is true → **P0** (Service failure, business impact, or no workaround)  
2. **Check for executive or urgent override**:  
   - If **(e OR f)** is true → **P1** (Executive sender or explicit urgent request)  
3. **Default**:  
   - If none of the above → **P3** (No critical conditions met)  

**Verification**  
- Confirm P0 when service failure, business impact, and deadline are present  
- Confirm P1 when executive sender or urgent request exists without higher-priority conditions  
- Confirm P3 when no critical conditions are met  

**Constraints / Guardrails**  
- Conditions are evaluated in priority order (highest to lowest)  
- Deadline (d) alone does not trigger P0 unless combined with a and b  
- Urgent request (f) overrides all conditions if present  
- Workaround (c) does not override P0 if a or b is present  

**Output**  
- Assigned priority level (P0, P1, P2, or P3) based on condition evaluation
