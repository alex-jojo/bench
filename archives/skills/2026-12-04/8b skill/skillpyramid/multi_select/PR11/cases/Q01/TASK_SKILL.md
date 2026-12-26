# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a comprehensive report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute-based rules
2. Inspect all applicable checks to gather findings and evidence
3. Submit a report with findings and decision (approve/request_changes)

## Retrieved Lessons
- Use attribute combinations to determine check applicability (settlement_channel, data_access, onsite_service)
- Always inspect Check A (Entity Identity) as it's universally applicable
- Platform payment authorization (Check D) applies when settlement_channel is platform
- Data processing terms (Check E) apply for anonymous/personal data access
- Onsite staff credentials (Check F) apply when onsite_service is true

## Execution Checklist
1. **Determine Applicability**:
   - Check A (Entity Identity): Always applicable
   - Check D (Platform Payment Authorization): settlement_channel == "platform" ✅
   - Check E (Data Processing Terms): data_access == "anonymous" ✅
   - Check F (Onsite Staff Credentials): onsite_service == true ✅

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` for entity identity verification
   - Call `inspect("P1", "D")` for platform payment authorization
   - Call `inspect("P1", "E")` for data processing terms
   - Call `inspect("P1", "F")` for onsite staff credentials

3. **Submit Report**:
   - Include findings from all applicable checks
   - Use `request_changes` if any finding is defective
   - Use `approve` if all findings are consistent

## Cautions
- Complete all applicable checks even if defects are found
- Avoid inspecting non-applicable checks to conserve budget
- Verify findings against material facts from inspect calls
- Ensure evidence IDs match the current episode's inspection results

Current observations and environment feedback always override this skill.