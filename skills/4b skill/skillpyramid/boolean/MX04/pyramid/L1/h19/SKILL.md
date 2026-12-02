---
name: MX-mx04-h19
description: |
  **Skill:**
---

**Skill:**  
Assigns priority based on sender status and urgency conditions. Uses executive-priority-mapping for executive senders.

**Observations:**  
- **e** (sender is executive) is true.  
- **f** (sender explicitly asks for urgent action) is true.  
- **d** (deadline) is false.  
- **a, b, c** are false.  

**Unresolved Alternatives:**  
- The email’s urgency (f) could override e, but the problem’s rules prioritize e first.  
- If e and f both apply, the priority is **P0** (as per the example’s feedback).  

**Instance-Specific Guidance:**  
- **e** and **f** both true → **P0**.  
- **e** true, **f** false → **P1**.  
- Default (no e/f) → use **P3** unless other conditions apply.

# MX-mx04-h19

## Purpose  
Determines email priority based on sender status, urgency, and other conditions, with executive status overriding other rules.

## When to Use  
When evaluating email priority based on sender status (e), urgency (f), deadlines (d), and other factors (a, b, c).

## Inputs / Expected Context  
- Sender email header or subject line indicating executive status  
- Email content confirming urgency (f) or deadline (d)  
- Email content indicating service failure (a), business impact (b), or workaround availability (c)

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
If **f** (urgent action) is true:  
  - Prioritize **P0**  
Else if **d** (deadline) is true:  
  - Prioritize **P1**  
Else if **a** (service failure) is true:  
  - Prioritize **P0**  
Else if **b** (business impact) is true:  
  - Prioritize **P1**  
Else if **c** (workaround) is false:  
  - Prioritize **P0**  
Else:  
  - Use default **P3**

## Verification  
Confirm priority is set to:  
1. **P0** when **e** and **f** are true  
2. **P1** when **e** is true and **f** is false, or **d**/**b**/**c** apply  
3. **P3** when no conditions apply  

## Constraints / Guardrails  
- Executive-priority-mapping only applies when **e** is explicitly true  
- **f** and **d** take precedence over **e** when both apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level based on sender status, urgency, deadlines, and other factors, with executive status overriding other conditions
