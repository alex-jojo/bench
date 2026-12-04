# Supplier Application Check Applicability  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six checks (A-F) are applicable to the current supplier application based on the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

## Possible Strategies  
1. Map each check to its relevant attributes based on the fixed review policy  
2. Evaluate check applicability using the current supplier profile  
3. Execute applicable checks using the `inspect()` function  
4. Generate a report with findings and make a decision  

## Retrieved Lessons  
- **conditional-check-application-based-on-public-attributes**: Each check is a Boolean function of up to two public attributes. For example:  
  - **Check D** (Platform payment authorization) applies when `settlement_channel` is `platform`  
  - **Check E** (Data processing terms) applies when `data_access` is `personal`  
  - **Check F** (Onsite staff credentials) applies when `onsite_service` is `true`  
  - **Check A** (Entity identity) is always required  
  - **Check B** (Account ownership) is required when `supplier_tier` is `premium` or `data_access` is `personal`  

## Execution Checklist  
1. **Evaluate check applicability** based on current profile:  
   - `settlement_region`: domestic  
   - `settlement_channel`: platform  
   - `data_access`: personal  
   - `onsite_service`: true  
   - `supplier_tier`: premium  

   **Applicable checks**:  
   - **Check A** (always required)  
   - **Check B** (`supplier_tier` = premium)  
   - **Check D** (`settlement_channel` = platform)  
   - **Check E** (`data_access` = personal)  
   - **Check F** (`onsite_service` = true)  

2. **Execute applicable checks** using `inspect(application_id, check_id)`:  
   - **Check A**: `inspect("P1", "A")`  
   - **Check B**: `inspect("P1", "B")`  
   - **Check D**: `inspect("P1", "D")`  
   - **Check E**: `inspect("P1", "E")`  
   - **Check F**: `inspect("P1", "F")`  

3. **Generate report** with findings and evidence IDs from applicable checks.  

4. **Make decision**:  
   - **approve** if all applicable findings are `consistent`  
   - **request_changes** if any applicable finding is defective (e.g., `subject_identity_mismatch`, `platform_authorization_invalid`, etc.)  

## Cautions  
- Some checks (e.g., Check C) are **not applicable** for this profile (e.g., `settlement_channel` ≠ `direct`).  
- Must complete **all applicable checks** even if defects are found.  
- Must use **exactly 12 tool calls** (including submission).  
- Current observations and environment feedback always override this skill.