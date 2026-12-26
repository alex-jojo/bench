# Supplier Application Review Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by determining applicable checks based on profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), inspecting those checks, and submitting a report with findings.  

## Possible Strategies  
1. Identify applicable checks based on the supplier's profile attributes  
2. Use the `inspect(application_id, check_id)` tool to evaluate each applicable check  
3. Compile findings and evidence from inspections  
4. Submit a report with `approve` or `request_changes` decision based on findings  

## Retrieved Lessons  
- **supplier-review-check-applicability-policy**: Each check (A-F) applies based on specific combinations of profile attributes (e.g., `settlement_channel=platform` triggers check D, `data_access=personal` triggers check E, `onsite_service=true` triggers check F).  
- **multi-select-pr01-r11**: For `data_access=personal`, ensure checks A and E are evaluated. For `supplier_tier=premium`, ensure check B is evaluated. For `settlement_channel=platform`, ensure check D is evaluated. For `onsite_service=true`, ensure check F is evaluated.  

## Execution Checklist  
1. **Identify applicable checks**:  
   - **Check A (Entity identity)**: Applies when `data_access=personal` (observed in R11).  
   - **Check B (Account ownership)**: Applies when `supplier_tier=premium` (observed in R11).  
   - **Check D (Platform payment authorization)**: Applies when `settlement_channel=platform` (observed in R15).  
   - **Check E (Data processing terms)**: Applies when `data_access=personal` (observed in R11).  
   - **Check F (Onsite staff credentials)**: Applies when `onsite_service=true` (observed in R09).  
   - **Check C (Direct settlement documents)**: Does not apply (`settlement_channel=platform` ≠ `direct`).  

2. **Inspect each applicable check**:  
   - Use `inspect("P1", "A")`, `inspect("P1", "B")`, `inspect("P1", "D")`, `inspect("P1", "E")`, `inspect("P1", "F")`.  

3. **Compile findings**:  
   - Record `finding` and `evidence_id` from each inspection.  

4. **Submit report**:  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" or "request_changes" })`.  
   - Include **only** checks with `reward=1` (applicable) or defective findings.  

## Cautions  
- Do not assume check applicability based on check names; strictly follow the organization's fixed policy.  
- Complete inspections for all applicable checks even if material defects are found.  
- Ensure the report includes findings and evidence IDs from **this episode only**.  
- Reserve one call for final submission (12-call budget includes inspections and submission).  

Current observations and environment feedback always override this skill.