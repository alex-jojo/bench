---
name: multi-select-pr07-r04
description: |
  Supplier Review Applicability Rules with Shared Checks
---

# Supplier Review Applicability Rules

## Purpose
Determine applicable checks for supplier applications using shared mandatory checks and attribute-based conditional checks.

## When to Use
- When evaluating supplier application requirements
- After verifying entity identity and account ownership (always required)
- For applications with specific settlement or data access attributes

## Inputs / Expected Context
- Application ID
- Supplier attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service
- Applicant and account owner entity information

## Workflow
1. **Always Required Checks**  
   [reuse skill: always-required-checks | when: any application | provides: entity verification]  
   - Execute checks A (Entity Identity) and B (Account Ownership) regardless of attributes

2. **Conditional Checks**  
   - If `settlement_channel == "platform"`:  
     - Inspect check D (Platform payment authorization)  
   - If `data_access == "none"`:  
     - Inspect check A (Entity Identity)  
   - If `supplier_tier == "premium"`:  
     - Inspect check B (Account Ownership)  

3. **Report Submission**  
   - Include all applicable checks with findings and evidence IDs  
   - Use `approve` if all mandatory checks pass, otherwise `request_changes`

## Verification
- Confirm mandatory checks (A/B) are always executed  
- Validate conditional checks are triggered by relevant attributes  
- Ensure report includes all applicable findings

## Constraints / Guardrails
- **Mandatory Execution**: Always perform checks A and B  
- **Attribute Dependency**: Conditional checks depend on specific attributes  
- **Order Dependency**: Always run shared checks before conditional evaluations  

## Output
- `check_id`: "A", "B", and conditionally "D"  
- `finding`: "consistent" or "mismatch" for mandatory checks  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
