# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required materials, and submitting review findings with a decision to approve or request changes.

## Possible Strategies
1. Analyze application attributes to determine applicable checks using attribute-based rules
2. Inspect all applicable checks in parallel to optimize tool call budget
3. Collect findings and evidence IDs for each inspected check
4. Submit report with findings, evidence IDs, and decision based on inspection results

## Retrieved Lessons
- Attribute-based-check-applicability: Checks are determined by at most two attributes
- Policy constraints: No check requires more than two attributes
- Inspection order: Checks are independent and can be inspected in any order
- Decision logic: Approve if all applicable checks pass; request changes if any check fails

## Execution Checklist
1. **Determine Applicable Checks**  
   - Evaluate attribute combinations:  
     - settlement_channel (platform) → Check D (Platform payment authorization)  
     - data_access (none) → Check E (Data processing terms)  
     - supplier_tier (standard) → No direct check impact  
     - onsite_service (false) → Check F (Onsite staff credentials) not applicable  
     - settlement_region (domestic) → Check C (Direct settlement documents) not applicable  

2. **Inspect Required Checks**  
   - Inspect Check D (Platform payment authorization)  
   - Inspect Check E (Data processing terms)  
   - Inspect Check F (Onsite staff credentials) if onsite_service is true (it's false, so skip)  

3. **Collect Findings**  
   - For each inspected check:  
     - Record finding (consistent/defective)  
     - Capture evidence_id from inspection results  

4. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs  
   - Decision:  
     - approve if all findings are consistent  
     - request_changes if any finding is defective  

## Cautions
- Attribute combinations determine check applicability, not individual attributes  
- Policy rules override intuitive assumptions about check requirements  
- Ensure checks are only performed when their attribute conditions are met  
- Maintain strict adherence to the fixed review policy across all applications  

Current observations and environment feedback always override this skill.