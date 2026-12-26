---
name: supplier-check-applicability-schema
description: |
  High-level schema for determining check applicability based on attribute combinations in supplier applications
---

# Supplier Application Check Applicability Schema

## Purpose
Determine which checks are applicable based on combinations of five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Each check depends on at most two attributes.

## When to Use
- When evaluating supplier applications
- When determining which checks to inspect based on attribute values
- When creating reusable check applicability rules

## Inputs / Expected Context
- Application attributes: settlement_region (domestic/overseas), settlement_channel (direct/platform), data_access (none/anonymous/personal), onsite_service (true/false), supplier_tier (standard/premium)
- Check-specific conditions defined by at most two attributes

## Workflow
1. **Attribute Extraction**: Identify the five public attributes from the application
2. **Check Applicability Evaluation**:
   - For each check, evaluate if the attribute combination matches its condition
   - Conditions are Boolean functions of at most two attributes
3. **Inspection**: Perform inspect calls for all applicable checks
4. **Report Submission**: 
   - Include all applicable checks with findings and evidence IDs
   - Use approve if all findings are consistent, otherwise request_changes

## Verification
- Confirm checks are only included when their attribute conditions are met
- Validate that each check depends on at most two attributes
- Ensure no attribute dependencies are missed or incorrectly assumed

## Constraints / Guardrails
- Fixed policy: Each check depends on at most two attributes
- No attribute order dependency
- Material defects do not invalidate applicability, only affect decision
- Must inspect all applicable checks regardless of findings

## Output
- List of applicable checks with findings and evidence IDs
- Decision: approve or request_changes based on findings
