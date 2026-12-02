# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by applying conditional checks based on attribute combinations and generating compliant review reports.

## Possible Strategies
1. Prioritize mandatory entity verification (Check A) as the foundational prerequisite
2. Apply conditional checks based on attribute values:
   - Check C (Direct settlement documents) for direct settlement channel
   - Check F (Onsite staff credentials) for true onsite service
3. Validate all applicable checks within the tool call budget
4. Submit comprehensive report with findings and evidence IDs

## Retrieved Lessons
- Always perform entity identity verification (Check A) as a mandatory prerequisite
- Conditional checks (C, F) depend on specific attribute values:
  - Check C applies when settlement_channel = "direct"
  - Check F applies when onsite_service = true
- Maintain thorough inspection even if defects are found
- Prioritize checks that align with the application's attribute profile

## Execution Checklist
1. **Check A (Entity identity)** - Always required
   - Call: inspect("P1", "A")
   - Verify applicant's name matches credential

2. **Check C (Direct settlement documents)** - Applicable when settlement_channel = "direct"
   - Call: inspect("P1", "C")
   - Validate document number, issuer verification, and validity

3. **Check F (Onsite staff credentials)** - Applicable when onsite_service = true
   - Call: inspect("P1", "F")
   - Confirm staff credentials and employment status

4. **Submit Report**
   - Call: submit_report("P1", {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},
         {"check_id": "C", "finding": "consistent", "evidence_id": "M3"},
         {"check_id": "F", "finding": "consistent", "evidence_id": "M6"}
       ],
       "decision": "approve"
     })

## Cautions
- Attribute dependencies may change applicability of checks
- Ensure all checks are evaluated even after defects are found
- Monitor tool call budget (12 calls max)
- Verify findings match inspection results before submission
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.