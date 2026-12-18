---
name: multi-select-pr08-r04
description: |
  Supplier Application Check Applicability Rules with Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determines which checks (A-D) apply to a supplier application based on attribute combinations, using reusable checks for mandatory entity identity (A) and account ownership (B).

## When to Use
- When evaluating check applicability for supplier applications
- When settlement_channel is "platform" (for Check D)
- Always requires checks A and B regardless of other attributes

## Inputs / Expected Context
- Application ID
- Supplier_tier, settlement_region, settlement_channel, data_access, onsite_service attributes
- Applicant's name, credential, entity ID, and account owner's entity ID

## Workflow
1. **Check A (Entity Identity)**  
   [reuse skill: always-required-checks-a-b | when: verifying entity identity | provides: mandatory identity verification]  
   - Use `inspect(application_id, "A")` to verify applicant name matches credential name.  
   - Record finding and evidence ID from successful inspection.  

2. **Check B (Account Ownership)**  
   [reuse skill: always-required-checks-a-b | when: verifying account ownership | provides: mandatory entity ID match]  
   - Use `inspect(application_id, "B")` to verify applicant entity ID matches account owner's entity ID.  
   - Record finding and evidence ID from successful inspection.  

3. **Check D (Platform Payment Authorization)**  
   - Inspect application with check "D" if settlement_channel is "platform"  
   - Record finding and evidence ID from successful inspection  

4. **Submit Report**  
   - Include findings for all inspected checks with evidence IDs  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`  

## Verification
- Confirm mandatory checks A and B are always inspected via reuse  
- Ensure conditional check D is only applied when settlement_channel is "platform"  
- Validate that no attribute dependencies override the always-required nature of A and B  

## Constraints / Guardrails
- **Always Required**: Checks A and B must be inspected for all applications via reuse  
- **No Attribute Dependencies**: Applicability of A and B is not tied to settlement_region, settlement_channel, or other attributes  
- **Conditional Check D**: Only applies when settlement_channel is "platform"  
- **Material Quality**: Defective findings require `request_changes` but do not invalidate check requirements  

## Output
- Findings for Check A, B, and D (if applicable) with evidence IDs  
- Decision: `approve` or `request_changes` based on findings
