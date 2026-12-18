---
name: multi-select-pr06-r05
description: |
  Supplier Review Applicability Rules with Shared Checks
---

# Supplier Review Applicability Rules

## Purpose
Determines which checks apply to a supplier application based on its attributes and executes required inspections.

## When to Use
When reviewing a supplier application to identify applicable checks and submit findings.

## Inputs / Expected Context
- Application attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`
- Inspection evidence from the review process

## Workflow
1. **Check Applicability**: Use the rules below to determine which checks apply based on the application's attributes.
2. **Inspect Required Checks**: Perform inspections in any order, prioritizing checks with clear rules (e.g., A, B, C, F).
3. **Handle Unresolved Checks**: For D and E, inspect based on additional attributes if new evidence is available.
4. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `request_changes` if any finding is defective.

## Verification
- Confirm that all applicable checks are included in the report.
- Ensure findings match inspection evidence and application attributes.

## Constraints / Guardrails
- Checks depend on at most two public attributes.
- Always execute checks A and B regardless of other attributes.

## Output
- Report with applicable checks, findings, and evidence IDs.
- Decision: `approve` or `request_changes`

#### **Check A (Entity Identity)**  
[reuse skill: check-a-entity-identity | when: always | provides: entity verification]  
**Applicability Rule**: Always required.  
**Observations**:  
- Reward 1 for check A, confirming applicability. The application's `data_access` is `anonymous`, aligning with the rule.  

#### **Check B (Account Ownership)**  
[reuse skill: always-applicable-checks | when: always | provides: ownership verification]  
**Applicability Rule**: Always required.  
**Observations**:  
- Reward 1 for check B, confirming applicability. The application's `supplier_tier` is `premium`, matching the rule.  

#### **Check C (Direct Settlement Documents)**  
**Applicability Rule**: Required when `settlement_channel` is `direct`.  
**Observations**:  
- Reward 1 for check C, confirming applicability. The application's `settlement_channel` is `direct`.  

#### **Check D (Platform Payment Authorization)**  
**Applicability Rule**: Unresolved.  
**Observations**:  
- No inspection or reward recorded. Could depend on `settlement_channel` (platform) or `settlement_region` (overseas).  

#### **Check E (Data Processing Terms)**  
**Applicability Rule**: Unresolved.  
**Observations**:  
- No inspection or reward recorded. Could depend on `data_access` (anonymous) or `onsite_service` (false).  

#### **Check F (Onsite Staff Credentials)**  
**Applicability Rule**: Required only when `onsite_service` is `true`.  
**Observations**:  
- Reward 0 for check F, indicating inapplicability. The application's `onsite_service` is `false`.
