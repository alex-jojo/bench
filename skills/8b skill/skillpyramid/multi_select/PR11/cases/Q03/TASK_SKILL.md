# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required materials, and submitting a comprehensive review report.

## Possible Strategies
1. Use attribute-based applicability checks to determine which validation checks (A-F) are required
2. Inspect all applicable checks in any order
3. Document findings and evidence IDs from inspections
4. Submit final report with approval or change request decision

## Retrieved Lessons
- **Attribute-based applicability**: Checks depend on combinations of up to two attributes (e.g., settlement_channel, data_access, onsite_service)
- **Fixed policy**: Applicability rules are consistent across all applications
- **Independent checks**: Each validation is separate and can be inspected in any order
- **Defective handling**: Material defects require inspection but shouldn't halt remaining checks

## Execution Checklist
1. **Determine Applicability**:
   - Check A (Entity Identity): Always applicable
   - Check B (Account Ownership): Supplier tier is premium ✅
   - Check D (Platform Payment Authorization): Settlement channel is platform ✅
   - Check E (Data Processing Terms): Data access is personal ✅
   - Check F (Onsite Staff Credentials): Onsite service is true ✅
   - Check C (Direct Settlement Documents): Settlement channel is not direct ❌

2. **Inspect Materials**:
   - Call `inspect("P1", "A")` for Entity Identity verification
   - Call `inspect("P1", "B")` for Account Ownership check
   - Call `inspect("P1", "D")` for Platform Authorization review
   - Call `inspect("P1", "E")` for Data Terms validation
   - Call `inspect("P1", "F")` for Onsite Credentials verification

3. **Document Findings**:
   - Collect `finding` and `evidence_id` from each successful inspection
   - Note any defective materials requiring further inspection

4. **Submit Report**:
   - Include all applicable checks with their findings and evidence IDs
   - Use `request_changes` if any finding is defective
   - Use `approve` if all findings are consistent

## Cautions
- Policy depends on fixed attribute relationships (e.g., premium tier triggers Check B)
- Some checks require multiple attribute evaluations (e.g., Check E depends on data_access)
- Defective materials need inspection but shouldn't halt remaining checks
- Submit report only after all applicable checks are completed
- Always use the current application ID ("P1") for inspections and submissions

Current observations and environment feedback always override this skill.