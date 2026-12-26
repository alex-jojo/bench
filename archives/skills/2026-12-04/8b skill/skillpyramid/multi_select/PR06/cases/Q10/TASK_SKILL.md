# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate check applicability using attribute interactions, gather verification evidence, and generate compliant submission reports for supplier applications.

## Possible Strategies
1. Determine applicable checks based on attribute values:
   - Check A (Entity identity): Always required
   - Check B (Account ownership): Always required
   - Check C (Direct settlement documents): Required when settlement_channel == "direct"
   - Check E (Data processing terms): Required when data_access == "personal"
   - Check F (Onsite staff credentials): Required when onsite_service == true

2. Execute inspections for all applicable checks in parallel within tool call budget

3. Compile findings with evidence IDs from inspection results

4. Submit comprehensive review report with decision based on findings consistency

## Retrieved Lessons
- From supplier-application-check-applicability-rules: 
  - Check C applies when settlement_channel is direct (current value: direct)
  - Check E applies when data_access is personal (current value: personal)
  - Check F applies when onsite_service is true (current value: true)
  - Checks A and B are always required regardless of attributes

## Execution Checklist
1. Call inspect(P1,A) to verify entity identity
2. Call inspect(P1,B) to verify account ownership
3. Call inspect(P1,C) to validate direct settlement documents
4. Call inspect(P1,E) to confirm data processing terms
5. Call inspect(P1,F) to check onsite staff credentials
6. After collecting all findings:
   - If any finding is defective (e.g., "subject_identity_mismatch"), use request_changes
   - If all findings are consistent, use approve
7. Call submit_report(P1,report) with collected checks, findings, and evidence IDs

## Cautions
- Stay within 12 tool call budget (reserve 1 call for submission)
- Inspect all applicable checks even if material is defective
- Verify findings match material_handles in initial observation
- Ensure no duplicate checks in report
- Watch for attribute interactions affecting multiple checks

Current observations and environment feedback always override this skill.