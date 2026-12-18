---
name: multi-select-pr07-r01
description: |
  Supplier Application Check Applicability Rules with reusable entity verification
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications using mandatory entity verification and conditional checks for settlement, data, and service attributes.

## When to Use
- When evaluating check applicability for supplier applications
- After verifying entity identity and account ownership
- When assessing conditional requirements based on application attributes

## Inputs / Expected Context
- Application ID
- Settlement_channel, settlement_region, data_access, onsite_service, supplier_tier
- Applicant name, credential name, entity ID, account owner entity ID

## Workflow
1. [reuse skill: always-required-checks | when: entity verification | provides: A and B]
   - Execute mandatory checks for entity identity (A) and account ownership (B)
   - These checks are always required regardless of application attributes

2. **Check C (Direct settlement documents)**  
   - If `settlement_channel == "direct"`:
     - Use `inspect(application_id, "C")` to verify document number, issuer, and validity

3. **Check E (Data processing terms)**  
   - If `data_access == "personal"`:
     - Use `inspect(application_id, "E")` to confirm purpose limitations, access controls, and deletion terms

4. **Decision Logic**  
   - If all applicable checks (A, B, C, E) pass: `approve`  
   - If any check fails: `request_changes`

## Verification
- Confirm mandatory checks (A, B) are delegated to reusable skill
- Validate conditional checks (C, E) are applied based on attribute values
- Ensure no attribute dependencies for mandatory checks

## Constraints / Guardrails
- **Mandatory**: Always execute A and B before conditional checks
- **Attribute Dependency**: C depends on settlement_channel, E depends on data_access
- **No Overlap**: Conditional checks (C, E) remain task-specific in this skill

## Output
- `check_id`: "A", "B", "C", or "E" as applicable
- `finding`: "consistent" or "defective" from inspect calls
- `evidence_id`: From inspect calls for each check
- `decision`: "approve" or "request_changes"
