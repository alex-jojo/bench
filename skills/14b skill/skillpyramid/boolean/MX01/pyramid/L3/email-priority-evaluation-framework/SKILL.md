---
name: email-priority-evaluation-framework
description: |
  A structured hierarchical framework for determining email priority levels (P0-P3) based on sequential condition checks involving service failure, business impact, deadlines, executive senders, and urgency requests.
---

# Email Priority Evaluation Framework  

## Purpose  
Define a standardized hierarchical process for assigning priority labels (P0-P3) to emails by evaluating conditions in a strict sequence, ensuring consistent urgency classification across all cases.  

## When to Use  
When prioritizing emails for action based on organizational rules that emphasize critical service failures, business impact, deadlines, and sender/urgency signals.  

## Inputs / Expected Context  
- Observations about the email content (service failure, business impact, workaround availability, deadline, sender role, urgency request)  
- Prioritization rules requiring strict sequential evaluation of conditions  

## Workflow  
1. **P0 Check**: Evaluate if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.  
2. **P1 Check**: If P0 fails, check if either (business impact + no workaround) or a deadline (d) is present. If true, assign **P1**.  
3. **P2 Check**: If P1 fails, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.  
4. **P3 Default**: If none of the above conditions apply, default to **P3**.  

## Verification  
- Confirm the first true condition in the sequence is applied.  
- Ensure no higher-priority condition is overlooked.  
- Validate that the default (P3) is used when all conditions fail.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order (P0 > P1 > P2 > P3).  
- A workaround (¬c) mitigates urgency but does not override deadlines (d) or executive requests (e).  
- Executive sender (e) alone does not override urgency requests (f) unless combined with other factors.  

## Output  
A priority label (P0, P1, P2, or P3) assigned based on the structured evaluation of the email's content and context.
