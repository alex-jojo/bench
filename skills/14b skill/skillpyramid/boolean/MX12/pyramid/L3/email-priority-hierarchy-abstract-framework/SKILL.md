---
name: email-priority-hierarchy-abstract-framework
description: |
  Define a generalized framework for evaluating email urgency based on a strict hierarchical evaluation of explicit conditions involving service status, customer impact, workaround availability, deadlines, sender role, and urgency requests.
---

# Email Priority Hierarchy Abstract Framework

## Purpose  
Establish a high-level methodology for determining email urgency (P0-P3) through a structured, condition-based evaluation hierarchy. This framework serves as the conceptual foundation for all specific implementations and validation cases.

## When to Use  
When designing, implementing, or validating email prioritization systems that rely on explicit factual conditions to assign urgency labels. Applicable to scenarios requiring strict hierarchical evaluation of service, impact, and urgency factors.

## Inputs / Expected Context  
- A structured email containing explicit mentions of:  
  - Service failure (a)  
  - Customer business impact (b)  
  - Workaround availability (c)  
  - Deadline (d)  
  - Executive sender (e)  
  - Urgent action request (f)  

## Workflow  
1. **Sequential Condition Evaluation**:  
   - Evaluate conditions in strict order: a → b → c → d → e → f.  
   - The first true condition determines the priority label (P0-P3) based on predefined rules.  
   - Lower-priority conditions cannot override higher-priority conditions once a match is found.  

2. **Priority Assignment Logic**:  
   - Higher urgency (P0) is triggered by critical combinations (e.g., service failure + impact + no workaround).  
   - Mid-level urgency (P1/P2) depends on secondary factors like deadlines, executive involvement, or urgency requests.  
   - Default to P3 if no conditions are met.  

## Verification  
Ensure the evaluation strictly follows the hierarchical order and applies the correct priority based on the first true condition. Validate against explicit policy rules governing condition precedence and overrides.

## Constraints / Guardrails  
- Conditions must be evaluated in the exact sequence: a → b → c → d → e → f.  
- Overrides depend on explicit policy (e.g., urgency requests (f) may override deadlines (d) under certain conditions).  
- Lower-priority conditions (e.g., deadlines or sender role) cannot override higher-priority conditions (e.g., service failure + impact) once a condition is matched.  

## Output  
A high-level abstraction of the email prioritization methodology, encapsulating the hierarchical evaluation framework used across all specific implementations.
