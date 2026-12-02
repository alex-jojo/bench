# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting materials, and submitting findings with a decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a report with decision (approve/request_changes)

## Retrieved Lessons
- Use attribute-based applicability checks from check-applicability-attribute-combinations
- Follow supplier review rules from multi-select-pr11-r15
- Apply provisional review logic from multi-select-pr11-r09

## Execution Checklist
1. **Identify Attributes**: 
   - settlement_region: overseas
   - settlement_channel: direct
   - data_access: anonymous
   - onsite_service: false
   - supplier_tier: standard

2. **Determine Applicable Checks**:
   - Check A (Entity Identity): Always applicable
   - Check B (Account Ownership): settlement_channel == "direct" → applicable
   - Check C (Direct Settlement Documents): settlement_channel == "direct" → applicable
   - Check E (Data Processing Terms): data_access == "anonymous" → applicable
   - Check F (Onsite Staff Credentials): onsite_service == false → not applicable
   - Check D (Platform Payment Authorization): settlement_channel == "direct" → not applicable

3. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` → Verify entity identity
   - Call `inspect("P1", "B")` → Check account ownership
   - Call `inspect("P1", "C")` → Validate direct settlement documents
   - Call `inspect("P1", "E")` → Confirm data processing terms

4. **Compile Findings**:
   - Collect `finding` and `evidence_id` from successful inspections
   - Check for defective findings (e.g., "subject_identity_mismatch")

5. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`
   - Use "request_changes" if any finding is defective

## Cautions
- Complete all applicable checks before submitting
- Attribute combinations may affect multiple checks
- Some checks may require material inspection even with defective findings
- Ensure each check is included exactly once in the report

Current observations and environment feedback always override this skill.