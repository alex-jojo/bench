---
name: multi-select-pr04-r07
description: |
  Supplier Application Check Applicability Rules with Entity Identity Reuse
---

# Supplier Application Check Applicability Rules

## Purpose
Determine applicable checks for supplier applications using entity identity verification as a mandatory prerequisite.

## When to Use
When evaluating supplier applications with conditional checks based on settlement_channel, data_access, and supplier_tier attributes.

## Inputs / Expected Context
- Application ID
- settlement_channel (platform/direct)
- data_access (anonymous/personal/none)
- supplier_tier (standard/premium)
- onsite_service (true/false)
- settlement_region (domestic/overseas)

## Workflow
1. **Inspect Entity Identity**  
   - Always inspect **[reuse skill: check-entity-identity | when: Always required | provides: Entity identity verification]**  
   - Verify applicant's name matches credential name through inspection  

2. **Conditional Inspections**  
   - If `settlement_channel` is "platform", inspect **Check D (Platform Payment Authorization)**  
   - If `data_access` is "anonymous", inspect **Check E (Data Processing Terms)**  
   - If `supplier_tier` is "premium", inspect **Check B (Account Ownership)**  

3. **Submit Report**  
   - Include applicable checks with findings and evidence IDs from inspections  
   - Use `approve` if all checks are consistent; otherwise use `request_changes`  

## Verification
Confirm inspection findings match expected conditions for each check. Defective material does not affect applicability rules.

## Constraints / Guardrails
- Must inspect entity identity for all applications
- Conditional checks depend on at most two attributes
- Untested conditions (e.g., settlement_region, onsite_service) may require additional data

## Output
Report with applicable checks, findings, evidence IDs, and approval status
