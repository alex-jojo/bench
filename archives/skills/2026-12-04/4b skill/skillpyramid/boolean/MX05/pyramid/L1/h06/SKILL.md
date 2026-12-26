---
name: MX-mx05-h06
description: |
  Determines email priority using a hierarchical assessment of six conditions and a default, with explicit focus on "no workaround available" (c) and its precedence over other factors.
---

# MX-mx05-h06: No Workaround Priority Assessment

## Purpose  
To prioritize emails where "no workaround available" (c) is explicitly stated, ensuring P2 is applied regardless of other conditions.

## When to Use  
- When an email explicitly states "no workaround available" (c) and no other overriding conditions are met.  
- To enforce P2 as the default when c is true, even if deadlines (d) or service failures (a) are present.  

## Inputs / Expected Context  
- Email content with factual claims (e.g., "no workaround available").  
- Boolean flags for all six conditions (a-f).  
- Default priority level (P3).  

## Workflow  
[reuse skill: hierarchical-priority-assessment | when: "no workaround available" (c) is true | provides: hierarchical priority evaluation]  
The skill delegates to the hierarchical-priority-assessment to evaluate all six conditions (a-f) in order. If "no workaround available" (c) is true, it assigns **P2** as per the hierarchy, overriding other conditions.  

## Verification  
- Confirm that "no workaround available" (c) is explicitly stated in the email.  
- Validate that the hierarchical-priority-assessment correctly applies the condition hierarchy.  

## Constraints / Guardrails  
- The reuse reference ensures all six conditions are evaluated in order (a → b → c → d → e → f).  
- "No workaround available" (c) takes precedence over other conditions when explicitly true.  
- The default (P3) applies only if none of the conditions are met.  

## Output  
A priority level (P0, P1, P2, or P3) determined by the hierarchical assessment, with P2 enforced when "no workaround available" (c) is explicitly stated.
