---
name: MX-mx04-h03
description: |
  **Skill:**
---

**Skill:**  
The priority is determined by the first true condition among the three ordered checks. If the customer's business is affected (b), the priority is **P1**. If a deadline is specified (d) or the sender explicitly requests urgent action (f), these conditions may override but are only evaluated if earlier conditions are false.  

**Observations:**  
- **b** (customer's business affected) is true → **P1**.  
- **d** (deadline) and **f** (urgent request) are also true but are not the first true condition.  

**Unresolved Alternatives:**  
- If the sender is an executive (e) or the service failure (a) is true, the priority could be **P0** or **P2**, but these are not applicable here.  
- The absence of a workaround (c) does not independently trigger a priority level.  

**Instance-Specific Guidance:**  
- **b** (customer's business affected) is the primary trigger for **P1** in this case.  
- Deadlines (d) and urgent requests (f) are secondary but do not override **b** in this ordering.  

**Label:** P1

# MX-mx04-h03 Priority Determination

## Purpose  
Determine email priority based on the first true condition among a, b, c, d, e, f, with executive status (e) overriding other conditions via a reusable skill.

## When to Use  
When evaluating email priority according to the organization's policy, checking conditions in order of urgency.

## Inputs / Expected Context  
- Email content and metadata (sender, subject, body, deadlines)  
- Prioritized conditions (a, b, c, d, e, f) as defined in the policy  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: MX-mx04-h03 | when: customer's business is affected (b) | provides: P1 priority]  
[reuse skill: MX-mx04-h03 | when: deadline (d) or urgent request (f) | provides: P0 or P2 priority]  

## Verification  
Confirm priority is set to P1 when:  
1. Sender is explicitly identified as executive  
2. No conflicting conditions (a, b, c, d) are true  
3. Feedback confirms P1 when e is true  

## Constraints / Guardrails  
- Only applies when e is explicitly true  
- Does not override other conditions when multiple facts apply  
- Assumes executive status is clearly defined in email context  

## Output  
Priority level P1 for emails from executives, overriding other priority rules
