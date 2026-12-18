---
name: multi-select-pr03-r06
description: |
  Supplier Review Check Applicability Rules with reused Check A
---

# Supplier Review Check Applicability Rules with reused Check A  

## Purpose
Determine applicable checks for supplier applications using mandatory Check A as a prerequisite and conditional rules for other checks.

## When to Use
When reviewing supplier applications, always perform Check A first, then apply conditional checks based on attribute values.

## Inputs / Expected Context
- Application attributes: `onsite_service`, `data_access`, `supplier_tier`, `settlement_region`, `settlement_channel`
- Entity verification record containing applicant name and credential name

## Workflow
[reuse skill: check-a-entity-identity | when: always required | provides: entity identity verification]
1. **Mandatory Check A**: Verify applicant's name matches entity credential name
2. **Conditional Checks**:
   - **Check F**: If `onsite_service` is `true`, inspect onsite staff credentials
   - **Check E**: If `data_access` is `anonymous` or `personal`, inspect data processing terms
3. **Submit Report**: Use findings and evidence IDs from inspections. Request changes if any finding is defective.

## Verification
Confirm all mandatory checks are completed first, then validate conditional checks based on attribute values.

## Constraints / Guardrails
- Check A must be completed before any other checks
- Conditional checks depend on specific attribute values
- Cannot skip Check A under any circumstances

## Output
Evidence of entity identity verification and conditional check results with corresponding evidence IDs
