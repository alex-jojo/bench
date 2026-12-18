# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks (A-F) based on public attributes, inspecting required documentation, and submitting findings with evidence IDs to approve or request changes.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the supplier profile
2. Inspect all applicable checks to gather evidence
3. Compile findings and submit final decision based on policy rules

## Retrieved Lessons
- Use the supplier-application-check-applicability-rules to determine check requirements based on:
  - Supplier tier (standard/premium)
  - Settlement region (domestic/overseas)
  - Settlement channel (direct/platform)
  - Data access (none/anonymous/personal)
  - Onsite service (true/false)

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check C (Direct Settlement Documents): Required when settlement_channel is direct  
   - Check F (Onsite Staff Credentials): Required when onsite_service is true  

2. **Inspect Applicable Checks**  
   - Call `inspect("P1", "A")` to verify entity identity match  
   - Call `inspect("P1", "C")` to validate direct settlement documents  
   - Call `inspect("P1", "F")` to confirm onsite staff credentials  

3. **Compile Findings**  
   - Collect `finding` and `evidence_id` from successful inspections  
   - Use `submit_report` with all applicable checks and findings  

4. **Final Decision**  
   - If any finding is defective (e.g., "subject_identity_mismatch"), use `request_changes`  
   - If all findings are consistent, use `approve`  

## Cautions
- Policy may require checks even if attributes suggest otherwise  
- Attribute values must be interpreted strictly per definitions  
- Check applicability is determined by policy, not check names  
- Reserve one call for submission; complete all inspections before final report  

Current observations and environment feedback always override this skill.