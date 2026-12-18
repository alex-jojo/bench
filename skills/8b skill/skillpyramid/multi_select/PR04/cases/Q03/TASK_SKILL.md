# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based supplier application review using predefined check applicability rules and inspection procedures.

## Possible Strategies
1. Evaluate applicability using attribute rules from shared skill
2. Inspect checks in order: A → B → D → E → F
3. Collect findings and evidence IDs
4. Submit report with final decision

## Retrieved Lessons
- Attribute-based check applicability rules from check-applicability-attribute-rules
- Inspection order from multi-select-pr04-r16
- Submission logic from multi-select-pr04-r20

## Execution Checklist
1. **Check A (Entity Identity)**: Always required
   - Call: inspect("P1", "A")
   - Verify: Compare applicant's name with credential

2. **Check B (Account Ownership)**: Required if supplier_tier == "premium"
   - Call: inspect("P1", "B")
   - Verify: Compare entity IDs

3. **Check D (Platform Payment Authorization)**: Required if settlement_channel == "platform"
   - Call: inspect("P1", "D")
   - Verify: Validate authorizing entity and signature

4. **Check E (Data Processing Terms)**: Required if data_access == "personal"
   - Call: inspect("P1", "E")
   - Verify: Confirm purpose limitations, access controls, deletion terms

5. **Check F (Onsite Staff Credentials)**: Required if onsite_service == true
   - Call: inspect("P1", "F")
   - Verify: Validate staff credentials and employer

6. **Final Submission**:
   - Call: submit_report("P1", {
       "checks": [
         {"check_id": "A", "finding": "...", "evidence_id": "..."},
         {"check_id": "B", "finding": "...", "evidence_id": "..."},
         {"check_id": "D", "finding": "...", "evidence_id": "..."},
         {"check_id": "E", "finding": "...", "evidence_id": "..."},
         {"check_id": "F", "finding": "...", "evidence_id": "..."}
       ],
       "decision": "approve/request_changes"
     })

## Cautions
- Always inspect all applicable checks even if defects are found
- Use "request_changes" if any finding is defective
- Attribute rules may differ from intuitive expectations
- Complete all inspections before submission
- Budget includes 12 tool calls (including submission)
Current observations and environment feedback always override this skill.