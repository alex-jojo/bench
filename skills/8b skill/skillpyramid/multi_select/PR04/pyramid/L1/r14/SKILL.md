---
name: multi-select-pr04-r14
description: |
  Determine applicable checks using attribute-based rules from a shared skill
---

## Purpose
Delegate check applicability evaluation to a shared attribute-based rules skill.

## When to Use
- When determining applicable checks for supplier applications
- When evaluating which checks to inspect based on attribute values

## Inputs / Expected Context
- Application attributes: settlement_channel, data_access, supplier_tier, onsite_service, settlement_region

## Workflow
[reuse skill: check-applicability-attribute-rules | when: attribute-based checks | provides: applicability rules]

## Verification
- Confirm attribute values trigger expected checks
- Validate findings align with shared skill's rules
- Ensure all required checks (A, B) are included

## Constraints / Guardrails
- Delegates applicability logic to shared skill
- Maintains required checks without reimplementation
- Follows policy constraints from shared skill

## Output
- List of applicable checks with evidence IDs
- Findings for each applicable check
- Final decision (approve/request_changes)

## Procedure for New Applications
1. **Apply Shared Rules**:  
   - Use the shared skill to determine applicable checks based on attributes.  
   - Always include Check A (Entity identity) and Check B (Account ownership).  

2. **Submit Report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective.  
   - Exclude unresolved checks unless additional data confirms conditions.  

## Citations
- Policy: Checks depend on at most two attributes, independent of IDs or material quality.
