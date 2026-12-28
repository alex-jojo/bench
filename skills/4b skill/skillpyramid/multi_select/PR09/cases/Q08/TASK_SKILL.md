# Supplier Review Check Applicability Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which supplier review checks (A–F) apply based on the five public attributes: settlement_region, settlement_channel, data_access, onsite_service, and supplier_tier. Apply the fixed review policy that requires checks to depend on at most two attributes.

## Possible Strategies
1. Evaluate each check against the five public attributes to determine applicability.
2. Apply the check if it meets the attribute-based condition.
3. Collect findings and evidence IDs from successful inspections.
4. Submit a report with applicable checks, their findings, and evidence IDs.
5. Use `approve` if all applicable checks are consistent, or `request_changes` if any check shows a defect.

## Retrieved Lessons
- **supplier-review-check-applicability-based-on-attributes**: Defines policy rules for check applicability.
- **multi-select-pr09-r20**: Determines applicability based on attributes (e.g., Check D applies when `settlement_channel` is "platform", Check E applies when `data_access` is "personal").

## Execution Checklist
1. **Check B (Account Ownership)**: Apply if `supplier_tier` is "premium".  
   - **Action**: Call `inspect("P1", "B")`.  
   - **Expected Outcome**: Consistent (entity IDs match) or defect (mismatch).  

2. **Check D (Platform Payment Authorization)**: Apply if `settlement_channel` is "platform".  
   - **Action**: Call `inspect("P1", "D")`.  
   - **Expected Outcome**: Consistent (authorized entity matches) or defect (signature invalid).  

3. **Check E (Data Processing Terms)**: Apply if `data_access` is "personal".  
   - **Action**: Call `inspect("P1", "E")`.  
   - **Expected Outcome**: Consistent (terms include purpose limitation, access controls, deletion) or defect (missing terms).  

4. **Check A (Entity Identity)**: Apply if `data_access` is "anonymous" (not applicable here).  
   - **Action**: Skip (not applicable).  

5. **Check C (Direct Settlement Documents)**: Apply if `settlement_channel` is "direct" (not applicable here).  
   - **Action**: Skip (not applicable).  

6. **Check F (Onsite Staff Credentials)**: Apply if `onsite_service` is "true" (not applicable here).  
   - **Action**: Skip (not applicable).  

## Cautions
- **Check A**: Applicability is unresolved in this context (data_access is "personal", not "anonymous").  
- **Check C and F**: Not applicable due to attribute mismatches.  
- **Policy Compliance**: Ensure checks depend on at most two attributes.  
- **Defect Handling**: If any check finds a defect (e.g., Check B's mismatch), submit `request_changes`.  

Current observations and environment feedback always override this skill.