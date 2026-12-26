# Supplier Application Check Applicability Policy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Determine which of the six supplier application checks (A-F) are applicable based on the application's attributes using the organization's fixed review policy.  

## Possible Strategies  
1. Map each check to its relevant attributes based on the fixed policy  
2. Evaluate checks against the application's settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier  
3. Execute applicable checks using the inspect tool  
4. Compile findings and submit a report with decision  

## Retrieved Lessons  
- **Check C (Direct settlement documents)** applies when `settlement_channel = "direct"` (confirmed in R02, R04, R08).  
- **Check E (Data processing terms)** applies when `data_access = "anonymous"` or `"personal"` (confirmed in R02, R09).  
- **Check F (Onsite staff credentials)** applies when `onsite_service = true` (confirmed in R02, R04).  
- **Check D (Platform payment authorization)** applies when `settlement_channel = "platform"` (confirmed in R19, R02).  
- **Check A (Entity identity)** and **Check B (Account ownership)** show inconsistent patterns across trajectories but are **not triggered** in the current profile (no attributes link them definitively).  

## Execution Checklist  
1. **Check C (Direct settlement documents):**  
   - Current profile: `settlement_channel = "direct"` → **Applicable**.  
   - Execute `inspect("P1", "C")`.  

2. **Check E (Data processing terms):**  
   - Current profile: `data_access = "anonymous"` → **Applicable**.  
   - Execute `inspect("P1", "E")`.  

3. **Check F (Onsite staff credentials):**  
   - Current profile: `onsite_service = false` → **Inapplicable**.  

4. **Check D (Platform payment authorization):**  
   - Current profile: `settlement_channel = "direct"` → **Inapplicable**.  

5. **Check A (Entity identity) and Check B (Account ownership):**  
   - No attributes in the current profile confirm their applicability (e.g., no entity ID mismatches or credential validity issues).  
   - **Do not execute** these checks.  

6. **After inspection:**  
   - Compile findings and `evidence_id` from **Check C** and **Check E**.  
   - If **any finding** is defective (e.g., `direct_settlement_material_invalid` or `data_terms_missing`), use `decision: "request_changes"`.  
   - If all findings are `consistent`, use `decision: "approve"`.  

7. **Submit report** using `submit_report("P1", {checks: [...], decision: ...})`.  

## Cautions  
- **Never assume** a check applies based solely on its name (e.g., "data processing terms" ≠ automatic applicability).  
- **Do not execute** checks not explicitly tied to the current profile's attributes.  
- **Reserve one call** for final submission.  
- Use exact `check_id` and `finding` codes from tool definitions.  

Current observations and environment feedback always override this skill.