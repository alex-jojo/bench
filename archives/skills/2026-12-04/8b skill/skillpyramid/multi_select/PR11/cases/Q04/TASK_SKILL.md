# Supplier Application Review Skill

This skill provides a reusable framework for reviewing supplier applications by evaluating check applicability based on attribute combinations, inspecting required checks, and submitting findings with a decision.

## Purpose
Systematically evaluate supplier applications using attribute-based check applicability, inspect required checks, and submit a decision (approve/request_changes) based on findings.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Submit a comprehensive report with findings and decision

## Retrieved Lessons
- Applicability rules from check-applicability-attribute-combinations:
  - Check A (Entity Identity): Always applicable
  - Check B (Account Ownership): Applicable if settlement_channel is direct or supplier_tier is premium
  - Check C (Direct Settlement Documents): Applicable if settlement_channel is direct
  - Check D (Platform Payment Authorization): Applicable if settlement_channel is platform
  - Check E (Data Processing Terms): Applicable if data_access is personal or anonymous
  - Check F (Onsite Staff Credentials): Applicable if onsite_service is true

## Execution Checklist
1. **Identify Applicable Checks**:
   - Check A: Always applicable (reward 1)
   - Check B: settlement_channel is direct → applicable (reward 1)
   - Check C: settlement_channel is direct → applicable (reward 1)
   - Check D: settlement_channel is direct → not applicable (reward 0)
   - Check E: data_access is personal → applicable (reward 1)
   - Check F: onsite_service is false → not applicable (reward 0)

2. **Inspect Applicable Checks**:
   - Call `inspect("P1", "A")` to verify entity identity
   - Call `inspect("P1", "B")` to check account ownership
   - Call `inspect("P1", "C")` for direct settlement documents
   - Call `inspect("P1", "E")` to review data processing terms

3. **Submit Report**:
   - Include findings from all applicable checks
   - Use `request_changes` if any finding is defective
   - Use `approve` if all findings are consistent

## Cautions
- Ensure correct attribute pairing for check applicability
- Verify material quality during inspections
- Complete all applicable checks even if defects are found
- Reserve one call for final submission

Current observations and environment feedback always override this skill.