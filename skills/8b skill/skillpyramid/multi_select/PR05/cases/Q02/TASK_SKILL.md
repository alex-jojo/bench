# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks using attribute-based rules, inspecting required evidence, and submitting a review decision based on findings.

## Possible Strategies
1. Use attribute-based logic to determine applicable checks from the five public attributes
2. Inspect each applicable check using the inspect tool
3. Collect findings and evidence IDs for all inspected checks
4. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- Attribute-based checks are determined by combinations of at most two attributes
- Checks are independent and can be inspected in any order
- Defective findings require request_changes decision
- All applicable checks must be inspected even if defects are found

## Execution Checklist
1. **Determine Applicability**: 
   - Check C (Direct settlement documents) applies when settlement_channel is direct and settlement_region is domestic
   - Check E (Data processing terms) applies when data_access is anonymous
   - Check A (Entity identity) applies when supplier_tier is premium (based on policy patterns)
   - Check B (Account ownership) is inapplicable due to missing entity ID information
   - Check D (Platform payment authorization) is inapplicable due to direct settlement channel
   - Check F (Onsite staff credentials) is inapplicable due to false onsite_service

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "C")` to verify direct settlement documents (material handle M3)
   - Call `inspect("P1", "E")` to verify data processing terms (material handle M5)
   - Call `inspect("P1", "A")` to verify entity identity (material handle M1)

3. **Collect Findings**:
   - Record `finding` and `evidence_id` from each successful inspection
   - Note defective findings (e.g., "direct_settlement_material_invalid") for decision making

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any check has a defective finding
   - Use `approve` if all applicable checks pass

## Cautions
- Some checks may lack required data in the profile, leading to inapplicability
- Ensure all checks are evaluated against the five attributes as per policy
- Do not assume check requirements based on names alone - follow attribute-based logic
- Reserve one call for submission to ensure all checks are inspected before final decision

Current observations and environment feedback always override this skill.