# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attributes, inspecting materials, and submitting a decision (approve/request_changes) based on findings.

## Possible Strategies
1. **Determine Applicable Checks**: Use attribute-based rules to identify which checks (A, B, D) apply to the current application.
2. **Inspect Materials**: Execute `inspect` calls for applicable checks to gather findings and evidence IDs.
3. **Submit Report**: Compile findings into a report and use `submit_report` to finalize the review.

## Retrieved Lessons
- **Check A (Entity identity)**: Always applicable (reward 1 in all observed cases).  
- **Check B (Account ownership)**: Always applicable (reward 1 in all observed cases).  
- **Check D (Platform payment authorization)**: Applicable if `settlement_channel == "platform"` (matches current application).  
- **Other Checks (C, E, F)**: Not applicable due to attribute mismatches (`data_access == "none"`, `onsite_service == false`).  

## Execution Checklist
1. **Inspect Check A**:  
   - Call: `inspect("P1", "A")`  
   - Verify: Finding is "consistent" (no identity mismatch).  
2. **Inspect Check B**:  
   - Call: `inspect("P1", "B")`  
   - Verify: Finding is "consistent" (account owner matches applicant).  
3. **Inspect Check D**:  
   - Call: `inspect("P1", "D")`  
   - Verify: Finding is "consistent" (platform authorization valid).  
4. **Submit Report**:  
   - Call: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"}  
       ],  
       "decision": "approve"  
     })`  

## Cautions
- **Attribute Dependencies**: Ensure checks are only inspected if their conditions are met (e.g., `settlement_channel == "platform"` for Check D).  
- **Budget Management**: Reserve one call for `submit_report` (12 calls allowed).  
- **Defective Findings**: If any check has a defective finding (e.g., "subject_identity_mismatch"), use `request_changes` instead of `approve`.  
- **No Unlisted Commands**: Only use `inspect` and `submit_report` as per the action space.  

Current observations and environment feedback always override this skill.