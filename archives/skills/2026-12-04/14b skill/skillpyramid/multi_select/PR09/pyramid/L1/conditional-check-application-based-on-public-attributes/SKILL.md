---
name: conditional-check-application-based-on-public-attributes
description: |
  Determine which supplier application checks are conditionally required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).
---

# Conditional Check Application for Supplier Reviews  

## Purpose  
Determine which of the six standard supplier application checks (A-F) are required for a given application by evaluating public attributes and applying attribute-specific rules.  

## When to Use  
When reviewing a supplier application and needing to determine which checks to perform based on the application's public attributes.  

## Inputs / Expected Context  
- Application attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- Access to the `inspect()` tool for individual checks.  

## Workflow  
1. **Evaluate attributes** to determine which checks are required:  
   - **Check A (Entity identity)**: Always required (no attribute dependency).  
   - **Check B (Account ownership)**: Required when `supplier_tier` is premium or `data_access` is personal (unconfirmed).  
   - **Check C (Direct settlement documents)**: Required when `settlement_channel` is direct.  
   - **Check D (Platform payment authorization)**: Required when `settlement_channel` is platform.  
   - **Check E (Data processing terms)**: Required when `data_access` is personal or anonymous.  
   - **Check F (Onsite staff credentials)**: Required when `onsite_service` is true.  

2. **Inspect applicable checks** using the `inspect()` tool.  
3. **Compile findings** and evidence IDs for all applicable checks.  
4. **Submit report**:  
   - Include only checks with confirmed applicability (reward = 1).  
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.  

## Verification  
- Ensure all checks with confirmed applicability are included in the report.  
- Confirm that no checks are included without evidence of applicability.  
- Validate that the decision aligns with the findings (e.g., `request_changes` if any defective findings are present).  

## Constraints / Guardrails  
- Do not assume always/never rules from single trajectories; attribute-based conditions require validation across multiple applications.  
- Unresolved checks (e.g., Check B's dependency on `supplier_tier`) must be explicitly tested before inclusion.  
- Material validity (e.g., defective findings) does not override applicability; a defective finding still requires the check to be included in the report.  

## Output  
A structured report containing:  
- An array of checks with `check_id`, `finding`, and `evidence_id` for applicable checks.  
- A decision of `approve` or `request_changes` based on findings.
