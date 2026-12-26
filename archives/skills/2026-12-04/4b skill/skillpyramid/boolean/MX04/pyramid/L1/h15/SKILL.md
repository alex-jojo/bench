---
name: MX-mx04-h15
description: |
  Determines email priority based on sender status and conditions
---

# Email Priority Determination  

## Purpose  
Assigns priority to emails based on sender status and condition evaluation  

## When to Use  
When evaluating email priority according to organizational rules  

## Inputs / Expected Context  
- Email content and metadata  
- Sender identity and role  
- Service failure status (a)  
- Customer impact (b)  
- Workaround availability (c)  
- Deadline presence (d)  

## Workflow  
[reuse skill: executive-priority-mapping | when: sender is executive | provides: P1 priority]  
[reuse skill: MX-mx04-h15-conditions | when: sender is not executive | provides: priority determination]  

## Verification  
Confirm priority is set to:  
1. P1 when sender is executive  
2. P0 when service failure (a) is true  
3. P0 when customer impact (b) is true  
4. P0 when no workaround (c) is true  
5. P3 when none of the above conditions are met  

## Constraints / Guardrails  
- Only applies when sender is not executive  
- Assumes condition facts (a, b, c, d) are accurately identified  
- Does not override executive status rule (e)  
- Preserves original condition evaluation logic  

## Output  
Priority level (P0, P1, P2, or P3) based on sender status and condition evaluation
