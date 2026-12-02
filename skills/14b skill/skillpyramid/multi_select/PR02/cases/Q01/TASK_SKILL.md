# Supplier Application Review Check Applicability  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of checks A-F apply to the current supplier application based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and submit a review report.  

## Possible Strategies  
1. Use the current application profile to determine which checks are required based on attribute combinations:  
   - **Check B** applies when `settlement_channel` is `platform` **and** `data_access` is `anonymous`.  
   - **Check D** applies when `settlement_channel` is `platform`.  
   - **Check E** applies when `data_access` is `anonymous`.  
   - **Check F** applies when `onsite_service` is `true`.  
2. Execute `inspect(application_id, check_id)` for each applicable check.  
3. Collect findings and evidence IDs from each inspection.  
4. Make `approve` decision only if all applicable checks are consistent; otherwise, `request_changes`.  

## Retrieved Lessons  
- From **supplier-review-check-applicability**: Each check is a Boolean function of at most two public attributes.  
- From **multi-select-pr02-r03**: When `data_access=anonymous` and `settlement_region=overseas`, **Check E** is required.  
- From **multi-select-pr02-r04**: **Check B** applies when `settlement_channel=platform` and `data_access=anonymous`.  

## Execution Checklist  
1. **Identify applicable checks**:  
   - **Check B**: `settlement_channel=platform` and `data_access=anonymous` → **Applicable**.  
   - **Check D**: `settlement_channel=platform` → **Applicable**.  
   - **Check E**: `data_access=anonymous` → **Applicable**.  
   - **Check F**: `onsite_service=true` → **Applicable**.  
   - **Check A/C**: No attributes match known conditions → **Not applicable**.  
2. **Execute inspections**:  
   - Call `inspect("P1", "B")`, `inspect("P1", "D")`, `inspect("P1", "E")`, and `inspect("P1", "F")`.  
   - Record findings and evidence IDs for each.  
3. **Compile report**:  
   - Include all applicable checks (B, D, E, F) with their findings and evidence IDs.  
   - **Decision**:  
     - `approve` if all findings are `consistent`.  
     - `request_changes` if any finding is defective (e.g., `subject_identity_mismatch`, `platform_authorization_invalid`, etc.).  

## Cautions  
- **Budget constraint**: Must not exceed 12 total tool calls (including submission).  
- **Single inspection**: Each check must be inspected only once.  
- **Decision logic**: Must evaluate all applicable checks, not just the first defect found.  
- **Attribute specificity**: Checks like A and C are not triggered by the current profile (`supplier_tier=standard`, `settlement_region=overseas`).  

Current observations and environment feedback always override this skill.