---
name: supplier-application-check-applicability-schema
description: |
  Abstract schema for evaluating check applicability based on attribute combinations
---

# Supplier Application Check Applicability Schema

## Purpose
Define the procedural framework for determining which checks (A–F) apply to a supplier application based on attribute combinations. Each check is conditionally required by at most two attributes, following a fixed policy.

## When to Use
- When evaluating applicability of checks A–F for a supplier application
- When determining which checks to inspect based on application attributes
- When submitting findings and decisions for review

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check applicability rules defined by at most two attributes per check
- Inspection results from prior checks

## Workflow
1. **Attribute Evaluation**  
   - Extract values for `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region` from the application.

2. **Check Selection**  
   - Inspect checks based on attribute combinations:  
     - **Check A**: Always required (no attribute dependency)  
     - **Check B**: Required if `supplier_tier == "premium"` or `entity IDs match`  
     - **Check C**: Required if `settlement_channel == "direct"`  
     - **Check D**: Required if `settlement_channel == "platform"`  
     - **Check E**: Required if `data_access != "none"` (i.e., "anonymous" or "personal")  
     - **Check F**: Required if `onsite_service == true`  

3. **Inspection Order**  
   - Inspect mandatory checks (A, B) first.  
   - Inspect conditional checks (C, D, E, F) based on attribute values.  
   - Complete all applicable checks even after defects are found.

4. **Decision Making**  
   - Use `approve` if all applicable checks have valid findings.  
   - Use `request_changes` if any applicable check has a defective finding.  

5. **Submission**  
   - Submit findings with evidence IDs from successful inspections.  
   - Reserve one tool call for `submit_report`.

## Verification
- Confirm all applicable checks are inspected and documented.  
- Validate findings against inspection results and attribute values.  
- Ensure decisions align with policy constraints (max two attributes per check).

## Constraints / Guardrails
- **Attribute Limit**: Each check depends on at most two attributes.  
- **No Overlap**: Checks are independent; no attribute affects multiple checks.  
- **Material Validity**: Defective material does not invalidate applicability rules.  
- **Budget**: 12 tool calls (including submission).  

## Output
- List of applicable checks with findings and evidence IDs.  
- Final decision: `approve` or `request_changes`.
