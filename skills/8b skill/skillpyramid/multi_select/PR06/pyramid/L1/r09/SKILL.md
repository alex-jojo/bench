---
name: multi-select-pr06-r09
description: |
  Determines applicable checks for supplier applications using shared entity verification
---

# Supplier Application Check Applicability Rules  

## Purpose
Identifies which checks are required for a supplier application based on its attributes, reusing shared entity verification for identity confirmation.

## When to Use
When evaluating a supplier application, this skill determines which checks (A-F) are applicable based on the application's public attributes.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Applicant's entity name and credential
- Account owner's entity ID
- Applicant's entity ID

## Workflow
1. **Entity Verification**: [reuse skill: check-a-entity-identity | when: always | provides: entity name confirmation]
2. **Conditional Checks**:  
   - Check C (Direct settlement documents): Required if `settlement_channel == "direct"`  
   - Check E (Data processing terms): Required if `data_access == "personal"`  
3. **Unresolved Checks**:  
   - Check D (Platform payment authorization): Depends on `settlement_channel == "platform"`  
   - Check F (Onsite staff credentials): Depends on `onsite_service == "true"`  
4. **Submit Report**:  
   - Include findings from entity verification and conditional checks (C/E)  
   - Use "request_changes" if any findings are defective  
   - Handle unresolved checks (D/F) based on attribute values  

## Verification
- Confirm entity verification (Check A) is executed with findings "pass" or "fail"  
- Validate conditional checks (C/E) are only performed when their attributes are met  
- Ensure unresolved checks (D/F) are flagged for further inspection when applicable  

## Constraints / Guardrails
- Always execute entity verification (Check A) regardless of other attributes  
- Conditional checks (C/E) must respect their attribute dependencies  
- Unresolved checks (D/F) require additional data for applicability determination  

## Output
- Finding from entity verification (Check A)  
- Decision: "approve" or "request_changes" based on defectiveness of findings  
- Notes on unresolved checks (D/F) requiring further inspection
