---
name: multi-select-pr08-r18
description: |
  Supplier Application Review Rules with Reuse of Always Required Checks
---

# Supplier Application Review Rules

## Purpose
Provides a structured review process for supplier applications, delegating mandatory checks to a reusable skill while retaining specific rules for other checks.

## When to Use
- When reviewing supplier applications requiring mandatory entity identity (A) and account ownership (B) checks
- For applications where other checks (C-F) apply based on attributes like settlement_channel or supplier_tier

## Inputs / Expected Context
- Application ID
- Applicant's name and credential name (for Check A)
- Applicant's entity ID and account owner's entity ID (for Check B)
- Settlement_channel, data_access, onsite_service, and supplier_tier attributes
- Application-specific evidence from inspect calls

## Workflow
1. **Delegate Mandatory Checks**  
   [reuse skill: always-required-checks-a-b | when: application review | provides: entity identity and account ownership verification]  
   - Automatically perform Check A and B using the reusable skill  
   - Collect findings and evidence IDs from the delegated skill  

2. **Inspect Conditional Checks**  
   - Use `inspect` for checks matching these rules:  
     - Check C (Direct Settlement Documents) if `settlement_channel` is "direct"  
     - Check E (Data Processing Terms) if `data_access` is "personal" and `supplier_tier` is "premium"  
     - Check F (Onsite Staff Credentials) if `onsite_service` is "true"  

3. **Submit Report**  
   - Include findings from all applicable checks (A-B via reuse, C-E-F via inspection)  
   - Use `request_changes` if any check has a defective finding  
   - Final decision based on all check results  

## Verification
- Confirm mandatory checks (A-B) are delegated to the reusable skill  
- Validate conditional checks (C-E-F) are inspected based on attribute values  
- Ensure findings from all checks are included in the report  

## Constraints / Guardrails
- **Mandatory Delegation**: Checks A and B must always use the reusable skill  
- **Attribute Independence**: Other checks (C-E-F) remain dependent on their specified attributes  
- **No Overriding**: No attribute combinations can bypass the requirement for A and B  

## Output
- Findings from Check A and B via the reusable skill  
- Findings from inspected checks (C-E-F) with evidence IDs  
- Decision: `approve` or `request_changes` based on all check results
