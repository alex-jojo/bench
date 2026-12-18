---
name: supplier-checks-applicability
description: |
  Determines applicable checks for supplier applications using reusable atomic skills
---

# Supplier Application Check Applicability Rules

## Purpose
Evaluates which checks (A-F) are required for a supplier application based on attribute values and historical patterns, using reusable atomic skills for mandatory checks.

## When to Use
- When determining check applicability for a supplier application
- When assessing required checks based on settlement_channel, data_access, and other attributes
- After verifying mandatory checks (A and B) through a reusable atomic skill

## Inputs / Expected Context
- Application ID
- Settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Applicant's name, credential name, entity ID, account owner's entity ID

## Workflow
1. **Reuse Atomic Skill for Mandatory Checks**  
   [reuse skill: always-required-checks-a-b | when: verifying entity identity and account ownership | provides: mandatory checks A and B]  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")` to verify entity identity and account ownership  
   - Record findings and evidence IDs from successful inspections  

2. **Check C (Direct Settlement Documents)**  
   - Applicable if `settlement_channel` is **direct**  
   - Use `inspect(application_id, "C")` to verify document number, issuer verification, and validity  

3. **Check D (Platform Payment Authorization)**  
   - Applicable if `settlement_channel` is **platform**  
   - Use `inspect(application_id, "D")` to verify authorizing entity and signature  

4. **Check E (Data Processing Terms)**  
   - Applicable if `data_access` is **personal**  
   - Use `inspect(application_id, "E")` to verify purpose limitations, access controls, and deletion terms  

5. **Check F (Onsite Staff Credentials)**  
   - Applicable if `data_access` is **not personal** (i.e., anonymous or none)  
   - Use `inspect(application_id, "F")` to verify staff credentials and validity  

6. **Submit Report**  
   - Include findings for all applicable checks with evidence IDs  
   - Use `approve` if all findings are consistent; use `request_changes` if any defective findings are found  

## Verification
- Confirm mandatory checks (A and B) are inspected through the atomic skill  
- Validate attribute-based checks (C-F) align with observed patterns  
- Ensure no attribute dependencies override the mandatory nature of A and B  

## Constraints / Guardrails
- **Mandatory Checks**: A and B must always be inspected, regardless of other attributes  
- **Attribute Dependencies**: C-F depend on specific attributes as documented  
- **No Overriding Conditions**: No attribute combination can invalidate the requirement for A and B  
- **Defective Material**: Defective findings require `request_changes` but do not negate check applicability  

## Output
- Findings for all applicable checks (A-F) with evidence IDs  
- Decision: `approve` or `request_changes` based on findings
