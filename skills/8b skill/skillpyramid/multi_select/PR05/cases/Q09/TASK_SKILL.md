# Supplier Application Review Skill

This skill provides a reusable framework for reviewing supplier applications by determining applicable checks based on attribute combinations, inspecting required evidence, and submitting a final decision. The agent must adapt this framework to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by inspecting checks based on attribute combinations, collecting findings, and submitting a decision (approve/request_changes) according to fixed review policy.

## Possible Strategies
1. Determine applicable checks using attribute-based rules (up to two attributes per check)
2. Inspect all applicable checks in parallel
3. Collect findings and evidence IDs from inspections
4. Submit report with findings and decision based on inspection results

## Retrieved Lessons
- **multi-select-pr05-r02**: Attribute-based check applicability evaluation using up to two attributes
- **multi-select-pr05-r17**: Framework for selecting checks based on attribute values
- **multi-select-pr05-r18**: Policy enforcement for up to two attribute dependencies per check

## Execution Checklist
1. **Determine Applicable Checks**:
   - Check D (Platform payment authorization): settlement_channel = platform
   - Check E (Data processing terms): data_access = personal

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "D")` to verify platform authorization
   - Call `inspect("P1", "E")` to confirm data processing terms

3. **Collect Findings**:
   - Record `finding` and `evidence_id` from each inspection

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs
   - Use `request_changes` if any finding is defective
   - Use `approve` if all applicable checks pass

## Cautions
- Only inspect checks that apply based on attribute combinations
- Complete all applicable checks even after finding defects
- Do not assume requirements based on check names alone
- Follow fixed review policy across all applications

Current observations and environment feedback always override this skill.