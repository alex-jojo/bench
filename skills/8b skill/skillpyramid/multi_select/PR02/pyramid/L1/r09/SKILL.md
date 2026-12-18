---
name: multi-select-pr02-r09
description: |
  Supplier Application Review Rules with Reuse
---

# Supplier Application Review Rules

## Purpose
Determine applicable checks for supplier applications using attribute-based rules.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check applicability rules defined by at most two attributes

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Evaluate Applicability**:  
   Use the attribute-based-check-conditions skill to determine which checks are applicable based on the application's attributes.  
   - Check F: `onsite_service == "true"` and `supplier_tier == "premium"`  
   - Check B: `supplier_tier == "premium"`  
   - Check E: `data_access == "personal"`  
   - Check C: `settlement_channel == "direct"`  
   - Check D: `settlement_channel == "platform"`  
   - Check A: Always applicable  

2. **Inspect Checks**:  
   For each applicable check, call `inspect(application_id, check_id)` to gather findings and evidence.  

3. **Collect Findings**:  
   Aggregate findings from all inspected checks, including `finding` and `evidence_id` for each.  

4. **Submit Report**:  
   Use `submit_report(application_id, report)` with the collected findings. Include all applicable checks exactly once.  
   - Decision: `approve` if no defective findings, `request_changes` if any applicable finding is defective.  

## Verification
- Confirm all checks from the attribute-based-check-conditions are evaluated.  
- Validate findings against the defined attribute conditions.  
- Ensure all applicable checks are inspected and reported.  

## Constraints / Guardrails
- Always inspect checks with unconditional applicability (e.g., Check A).  
- Complete all checks even if defects are found.  
- Must be used as a lower-level atomic skill by higher-level policies.  

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
