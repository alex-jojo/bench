---
name: mx-email-priority-framework
description: |
  A structured hierarchical system for evaluating email urgency based on sequential condition checks
---

## Purpose  
Define a standardized decision-making framework for assigning email priorities (P0-P3) by evaluating conditions in a strict order, with higher-priority conditions overriding lower ones.

## When to Use  
When determining email priority based on service status, deadlines, sender role, and urgency requests through structured condition evaluation.

## Inputs / Expected Context  
- Email content with explicit flags for service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgency request (f).  
- Clear understanding of the condition evaluation sequence (P0 > P1 > P2 > P3).

## Workflow  
1. **P0 Check**:  
   - If **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true, assign **P0** immediately.  
   - This takes precedence over all other conditions.  

2. **P1 Check**:  
   - If **d (deadline)** is stated **and** **e (executive sender)** is true, assign **P1**.  
   - This overrides P2 and P3 but is secondary to P0.  

3. **P2 Check**:  
   - If **e (executive sender)** is true **and** **f (urgent request)** is explicitly made, assign **P2**.  
   - This applies only if P0 and P1 conditions are not met.  

4. **Default to P3**:  
   - If none of the above conditions are met, assign **P3**.  
   - This includes cases where urgency requests (f) exist without executive status (e), or deadlines (d) without executive senders (e).  

## Verification  
- Confirm that conditions are evaluated in strict sequence (P0 > P1 > P2 > P3).  
- Validate that no lower-priority condition overrides a higher one.  
- Ensure that explicit urgency requests (f) are only considered when paired with executive senders (e) for P2.  

## Constraints / Guardrails  
- **Sequential Evaluation**: Conditions must be checked in the specified order; earlier conditions take precedence.  
- **Deadline Requirements**: A deadline (d) alone does not trigger P1 unless paired with an executive sender (e).  
- **Urgency Requirements**: Urgency requests (f) only elevate priority to P2 when paired with an executive sender (e).  
- **Workaround Consideration**: A workaround (¬c) reduces urgency, even with business impact (b) or urgency requests (f).  

## Output  
A prioritized email label (P0, P1, P2, or P3) based on the hierarchical condition evaluation, ensuring consistency across all email triage scenarios.
