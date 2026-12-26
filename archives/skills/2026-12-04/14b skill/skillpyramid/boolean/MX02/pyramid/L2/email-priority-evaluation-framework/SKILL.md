---
name: email-priority-evaluation-framework
description: |
  Abstract framework for determining email priority levels (P0-P3) through structured condition evaluation, composed of specific rule-based subskills for condition combinations.
---

# Email Priority Evaluation Framework  

## Purpose  
Define the overarching schema for evaluating email priorities based on six organizational conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) through a hierarchical evaluation process.  

## When to Use  
When establishing or documenting the organizational policy for email triage, or when composing lower-level skills to handle specific condition combinations.  

## Inputs / Expected Context  
- Organizational priority policy rules  
- Email content with potential condition markers (a-f)  
- No prior context required beyond the email content  

## Workflow  
1. **Structured Condition Evaluation**:  
   - Evaluate conditions in a predefined sequence (a-f) as outlined in `email-priority-condition-evaluation`.  
   - Apply the first true condition in the hierarchy to assign a priority level (P0-P3).  

2. **Subskill Composition**:  
   - Use `MX-mx02-hXX` subskills to handle specific condition combinations (e.g., `h12` for a+b+c=P0, `h18` for e+f=P0, `h20` for f+c=P2).  
   - Each subskill encapsulates a validated rule for mapping condition sets to priority levels.  

3. **Default Handling**:  
   - If no conditions apply, default to P3 as per `email-priority-condition-evaluation`.  

## Verification  
Ensure all subskills (`MX-mx02-hXX`) align with the hierarchical evaluation sequence and that the framework correctly delegates to the appropriate subskill for each condition combination.  

## Constraints / Guardrails  
- Subskills must not override the evaluation hierarchy defined in the main skill.  
- Default priority (P3) is only applied when all subskills fail to match.  
- New subskills must be added without altering the existing evaluation order.  

## Output  
A unified priority evaluation system composed of subskills that collectively implement the organizational policy for email triage.
