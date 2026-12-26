---
name: email-priority-hierarchical-evaluation-abstract
description: |
  Abstract framework for determining email priority through hierarchical evaluation of six factual conditions in strict order of precedence.
---

# Email Priority Hierarchical Evaluation Framework  

## Purpose  
Define the overarching structure for evaluating email urgency by applying a strict sequence of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign priority labels (P0-P3).  

## When to Use  
Use when creating or refining email prioritization logic that relies on explicit factual conditions. This framework applies to scenarios where priority must be determined through a strict hierarchical evaluation of condition combinations.  

## Inputs / Expected Context  
- A standardized set of six factual conditions (a-f) derived from email content:  
  - a: Service failure reported  
  - b: Customer’s business affected  
  - c: No workaround available  
  - d: Deadline explicitly stated  
  - e: Sender is an executive  
  - f: Urgent action explicitly requested  
- A clear priority hierarchy where earlier conditions override later ones  

## Workflow  
1. **P0**: Assign if **a (service failure)** and **b (business impact)** are both true, regardless of other factors.  
2. **P1**: Assign if **d (deadline)** and **f (urgent request)** are both true, unless overridden by P0.  
3. **P2**: Assign if **e (executive sender)** is true, or **b (business impact)** with **c (no workaround)**, or **d (deadline)** with **f (urgent request)**, unless overridden by P0/P1.  
4. **P3**: Default priority if none of the above conditions are met.  

## Verification  
- Confirm that condition evaluation follows the strict hierarchical order (P0 > P1 > P2 > P3).  
- Validate that no higher-priority condition is overlooked due to missing facts or misinterpretation of triggers.  
- Ensure consistency with specific test cases (e.g., MX-mx06-h01 to h20) that demonstrate condition-to-priority mappings.  

## Constraints / Guardrails  
- Conditions must be evaluated in **strict sequence**, with earlier matches taking precedence.  
- **Executive sender (e)** and **urgent request (f)** combinations may influence P2 but do not override P0/P1.  
- **Workaround availability (c)** affects the evaluation of **b (business impact)** for P2.  

## Output  
A high-level abstract pattern for email prioritization that can be instantiated into specific rules (e.g., MX-mx06-hXX skills) while preserving the core hierarchical logic.
