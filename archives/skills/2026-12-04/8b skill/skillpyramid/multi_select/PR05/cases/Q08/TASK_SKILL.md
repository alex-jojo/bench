# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on public attributes and submitting compliant reports with findings and evidence.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks (A-F)
2. Inspect each applicable check's material compliance
3. Compile findings into a structured report
4. Make approval or change request decision based on findings

## Retrieved Lessons
- Use attribute relationships to determine check requirements:
  - Check A (Entity Identity): Always required
  - Check D (Platform Payment Authorization): Required if settlement_channel is platform
  - Check E (Data Processing Terms): Required if data_access is personal
- Inspect checks in any order but complete all applicable ones
- Submit report with findings and evidence IDs from inspections

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Verify applicant name matches credential using material handle M1
   - Finding: consistent/subject_identity_mismatch
   - Evidence ID: from inspect call

2. **Inspect Check D (Platform Payment Authorization)**  
   - Validate authorizing entity and signature verification using material handle M4
   - Finding: consistent/platform_authorization_invalid
   - Evidence ID: from inspect call

3. **Inspect Check E (Data Processing Terms)**  
   - Confirm purpose limitations, access controls, and deletion terms using material handle M5
   - Finding: consistent/data_terms_missing
   - Evidence ID: from inspect call

4. **Submit Report**  
   - Include findings from all applicable checks
   - Decision: approve (if all findings consistent) or request_changes (if defective findings exist)

## Cautions
- Attribute dependencies may change between episodes
- Material defects require continued inspection
- Budget constraints limit inspection calls (12 available)
- Always inspect all applicable checks before submitting
- Use `request_changes` if any findings are defective

Current observations and environment feedback always override this skill.