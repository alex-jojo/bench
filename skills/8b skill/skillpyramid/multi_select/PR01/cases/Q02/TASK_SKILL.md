# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting findings with a decision.

## Possible Strategies
1. Use attribute combinations to identify applicable checks (A-F)
2. Inspect each applicable check using the inspect tool
3. Compile findings and submit report with decision

## Retrieved Lessons
- Check A (Entity Identity) is always required
- Check B (Account Ownership) applies when data_access is anonymous or supplier_tier is standard
- Check C (Direct Settlement Documents) applies when settlement_channel is direct
- Check D (Platform Payment Authorization) applies when settlement_channel is platform
- Check E (Data Processing Terms) applies when data_access is personal
- Check F (Onsite Staff Credentials) applies when onsite_service is true

## Execution Checklist
1. **Identify applicable checks** based on current profile:
   - Check A (Always required)
   - Check B (Data access is anonymous)
   - Check C (Settlement channel is direct)
2. **Inspect checks A, B, and C** using the inspect tool:
   - Call `inspect("P1", "A")` to verify entity identity (material handle M1)
   - Call `inspect("P1", "B")` to verify account ownership (material handle M2)
   - Call `inspect("P1", "C")` to verify direct settlement documents (material handle M3)
3. **Collect findings** from successful inspections:
   - For Check A: Verify applicant's name matches credential (finding: consistent/subject_identity_mismatch)
   - For Check B: Compare account owner's entity ID with applicant's (finding: consistent/account_owner_mismatch)
   - For Check D: Check document validity (finding: consistent/direct_settlement_material_invalid)
4. **Submit report** with all applicable checks and findings:
   - Include check_id, finding, and evidence_id from inspections
   - Use `approve` if all findings are consistent
   - Use `request_changes` if any findings are defective

## Cautions
- Some checks may require missing attribute information
- Policy rules may override intuitive expectations
- Must complete all applicable checks regardless of findings
- Defective findings (e.g., account_owner_mismatch) require request_changes but do not invalidate applicability

Current observations and environment feedback always override this skill.