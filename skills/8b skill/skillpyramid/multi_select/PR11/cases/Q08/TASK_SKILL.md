# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision with findings.

## Possible Strategies
1. Use attribute-based applicability rules to identify checks (A-F) that apply to the current application
2. Inspect all applicable checks in parallel where possible
3. Prioritize checks with clear applicability rules first
4. Use findings from inspections to determine final approval status

## Retrieved Lessons
- Attribute pairs determine check applicability (settlement_channel, data_access, supplier_tier, etc.)
- Premium-tier applications require specific checks (B, D, E)
- Platform settlements require platform authorization checks (D)
- Personal data access requires data processing terms verification (E)
- Always include entity identity check (A) as it's universally applicable

## Execution Checklist
1. **Determine Applicability**:
   - Check A (Entity Identity): Always applicable
   - Check B (Account Ownership): Applicable if supplier_tier == "premium"
   - Check D (Platform Payment Authorization): Applicable if settlement_channel == "platform"
   - Check E (Data Processing Terms): Applicable if data_access == "personal"
   - Check C (Direct Settlement): Not applicable (settlement_channel is platform)
   - Check F (Onsite Staff): Not applicable (onsite_service is false)

2. **Inspect Checks**:
   - Call `inspect("P1", "A")` for entity identity verification
   - Call `inspect("P1", "B")` for account ownership check
   - Call `inspect("P1", "D")` for platform authorization
   - Call `inspect("P1", "E")` for data processing terms

3. **Compile Findings**:
   - Collect findings and evidence IDs from successful inspections
   - Verify if any findings indicate material defects

4. **Submit Report**:
   - Use `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Include all applicable checks with their findings and evidence IDs
   - Use "request_changes" if any finding is defective

## Cautions
- Attribute combinations may require multiple checks (e.g., premium tier + platform channel)
- Always verify applicability before inspection to avoid unnecessary calls
- Some checks may have hidden dependencies not explicitly documented
- Reserve one call for submission to handle unexpected defects

Current observations and environment feedback always override this skill.