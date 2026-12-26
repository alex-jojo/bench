---
name: multi-select-pr04-r06
description: |
  Supplier Application Review Rules with Entity Identity Check
---

# Supplier Application Review Rules

## Purpose
Apply conditional checks to supplier applications, starting with mandatory entity verification.

## When to Use
- Always required for all supplier applications
- Conditional checks (B-F) apply based on attributes like supplier_tier, data_access, and onsite_service

## Inputs / Expected Context
- Application attributes: supplier_tier, data_access, settlement_region, settlement_channel, onsite_service
- Credential verification records
- Material handles for inspection evidence

## Workflow
1. [reuse skill: check-entity-identity | when: always | provides: entity verification]  
   - Verify applicant's name matches credential (required for all applications)

2. Check B (Account ownership):  
   - Apply if supplier_tier = "standard"  
   - Compare applicant entity ID with account owner ID

3. Check C (Direct settlement documents):  
   - Apply if data_access ≠ "none"  
   - Validate document number and issuer verification

4. Check D (Platform payment authorization):  
   - Apply if settlement_channel = "platform"  
   - Confirm authorizing entity and signature verification

5. Check E (Data processing terms):  
   - Apply if data_access ≠ "none"  
   - Verify purpose limitations and deletion terms

6. Check F (Onsite staff credentials):  
   - Apply if onsite_service = "true"  
   - Validate staff credentials and employment status

## Verification
- Confirm all applicable checks pass with valid findings
- Ensure evidence IDs match inspection results

## Constraints / Guardrails
- Check A is mandatory for all applications
- Conditional checks (B-F) require specific attribute values
- No attribute dependencies for Check A

## Output
- Report with applicable checks, findings, and evidence IDs
- "approve" if all required checks pass, else "request_changes"
