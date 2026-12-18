# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute-driven applicability rules and submit a compliant review report.

## Possible Strategies
1. Use attribute-based rules to determine applicable checks
2. Prioritize Check A (Entity Identity) as it's always required
3. Inspect applicable checks in any order
4. Submit findings with evidence IDs and make approval decision

## Retrieved Lessons
- **check-applicability-attribute-rules**: 
  - Check C applies when settlement_channel is "direct"
  - Check E applies when data_access is "personal"
  - Check B applies when supplier_tier is "premium"
  - Check D applies when settlement_channel is "platform"
  - Check F applies when onsite_service is true
  - Check A is always applicable

- **multi-select-pr04-r20**: 
  - Inspect checks based on attribute combinations
  - Use "request_changes" if any defective findings are detected
  - Submit report with all applicable checks and their evidence

## Execution Checklist
1. **Check A (Entity Identity)**: Always inspect first
   - Call: inspect("P1", "A")
   - Verify: Compare applicant's name with credential (finding: consistent/subject_identity_mismatch)

2. **Check C (Direct Settlement Documents)**: Apply since settlement_channel is "direct"
   - Call: inspect("P1", "C")
   - Verify: Validate document number, issuer verification, and validity on application date (finding: consistent/direct_settlement_material_invalid)

3. **Check E (Data Processing Terms)**: Skip since data_access is "anonymous" (not "personal")

4. **Check B (Account Ownership)**: Skip since supplier_tier is "standard" (not "premium")

5. **Check D (Platform Payment Authorization)**: Skip since settlement_channel is "direct" (not "platform")

6. **Check F (Onsite Staff Credentials)**: Skip since onsite_service is false

7. **Submit Report**:
   - Call: submit_report("P1", {
       "checks": [
         {"check_id": "A", "finding": "...", "evidence_id": "M1"},
         {"check_id": "C", "finding": "...", "evidence_id": "M3"}
       ],
       "decision": "approve" or "request_changes"
     })

## Cautions
- Always verify findings against actual material facts
- Continue inspecting all applicable checks even after finding defects
- Do not assume requirements based on option names
- Use evidence IDs from material_handles ("M1"-"M6") for each check
- Reserve one call for final submission

Current observations and environment feedback always override this skill.