---
name: multi-select-pr08-r12
description: |
  Applicability rules for supplier checks with mandatory identity and ownership verification
---

# Applicability Rules for Supplier Application Checks

## Purpose
Determines required checks for supplier applications by delegating mandatory entity identity (A) and account ownership (B) verification to a shared atomic skill, then applying attribute-based check rules.

## When to Use
- When evaluating check applicability for supplier applications
- When settlement_channel, data_access, or other attributes influence check requirements
- After verifying mandatory checks A and B through the shared skill

## Inputs / Expected Context
- Application ID
- Settlement_channel, data_access, onsite_service, supplier_tier attributes
- Applicant's name, credential name, entity ID, and account owner's entity ID (for mandatory checks)

## Workflow
1. [reuse skill: always-required-checks-a-b | when: verifying entity identity and account ownership | provides: mandatory checks A and B]
2. **Check C (Direct settlement documents)**  
   - Use `inspect(application_id, "C")` if `settlement_channel` is "direct".  
   - Record finding and evidence ID from successful inspection.  

3. **Check E (Data processing terms)**  
   - Use `inspect(application_id, "E")` if `data_access` is "anonymous".  
   - Record finding and evidence ID from successful inspection.  

4. **Conditional Checks**:  
   - Inspect D (Platform payment authorization) if `settlement_region` is "overseas"  
   - Inspect F (Onsite staff credentials) if `onsite_service` is "true"  
   - Inspect remaining checks based on `supplier_tier` attributes  

5. **Submit Report**  
   - Include findings for all applicable checks with their evidence IDs.  
   - Use `approve` if all checks are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm mandatory checks A and B are delegated to the shared skill.  
- Ensure other checks are inspected based on attribute dependencies.  
- Validate no attribute overrides the mandatory nature of A and B.  

## Constraints / Guardrails
- **Mandatory Delegation**: Checks A and B must always be delegated to the shared skill.  
- **Attribute Independence**: Applicability of other checks (C, E, D, F) depends on specific attributes.  
- **No Conflicts**: Ensure no duplicate checks or conflicting rules in the workflow.  

## Output
- Findings for all applicable checks with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
