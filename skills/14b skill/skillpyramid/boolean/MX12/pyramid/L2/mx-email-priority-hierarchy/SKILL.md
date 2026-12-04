---
name: mx-email-priority-hierarchy
description: |
  A hierarchical priority assignment system for email triage based on structured condition evaluation.
---

## Purpose  
Define a layered decision framework for assigning email priorities (P0-P3) by evaluating conditions in sequence, with higher-priority rules overriding lower ones.  

## When to Use  
When determining email priority based on service status, deadlines, sender role, and urgency requests.  

## Inputs / Expected Context  
- Email content with explicit flags for service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), and urgency request (f).  

## Workflow  
[reuse skill: mx-email-priority-framework | when: hierarchical condition evaluation | provides: priority assignment]

## Verification  
- Confirm that the highest-priority condition (P0 > P1 > P2 > P3) is applied in sequence.  
- Ensure no lower-priority condition overrides a higher one.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order; earlier conditions take precedence.  
- Deadlines (d) alone do not trigger P1 unless paired with an executive sender (e).  
- Urgency requests (f) only elevate priority if paired with an executive sender (e).  

## Output  
A prioritized email label (P0, P1, P2, or P3) based on the hierarchical condition evaluation.
