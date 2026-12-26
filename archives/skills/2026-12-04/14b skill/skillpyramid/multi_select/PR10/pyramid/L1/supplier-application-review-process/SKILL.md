---
name: supplier-application-review-process
description: |
  High-level pattern for conditional supplier application review based on public attributes
---

# Supplier Application Review Process  

## Purpose  
Evaluate supplier applications by conditionally inspecting checks based on public attributes (supplier_tier, settlement_channel, data_access, onsite_service, settlement_region) and making approval/changes decisions using standardized logic.  

## When to Use  
When processing a supplier application to ensure compliance with predefined rules, using attribute-based check applicability and decision logic.  

## Inputs / Expected Context  
- Application ID  
- Public attributes: supplier_tier, settlement_channel, data_access, onsite_service, settlement_region  
- Access to inspection tools (`inspect`, `submit_report`)  

## Workflow  
1. **Extract Public Attributes**: Identify the supplier's attributes from the application.  
2. **Determine Applicable Checks**: Use attribute-based rules to select checks (e.g., inspect Check C if `settlement_channel == "direct"`).  
3. **Inspect Checks**: For each applicable check, call `inspect(application_id, check_id)` to gather findings and evidence.  
4. **Compile Findings**: Aggregate results from all applicable checks, including findings and evidence IDs.  
5. **Make Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any defective finding is detected.  
6. **Submit Report**: Use `submit_report(application_id, report)` with findings and decision.  

## Verification  
- Confirm checks are applied based on correct attribute conditions (e.g., Check E only when `data_access != "none"`).  
- Validate that decisions align with organizational policy (e.g., no defective findings for approved applications).  

## Constraints / Guardrails  
- Each check depends on **at most two** public attributes.  
- Avoid inspecting checks not triggered by attribute conditions.  
- Use **only the provided tools** (`inspect`, `submit_report`).  

## Output  
A structured report with:  
- All applicable checks, their findings, and evidence IDs.  
- A decision (`approve` or `request_changes`) based on inspection outcomes.
