# Supplier Application Check Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of the six standard supplier application checks (A-F) are required based on public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier), execute them, and submit a compliance report.

## Possible Strategies
1. **Attribute-based check selection** using rules from retrieved skills:
   - Check A: Always required
   - Check B: Required if data_access is personal (unconfirmed, but applicable here)
   - Check C: Required if settlement_channel is direct
   - Check D: Required if settlement_channel is platform (not applicable here)
   - Check E: Required if data_access is personal or anonymous
   - Check F: Required if onsite_service is true

2. **Execute inspect()** for each applicable check using the current application ID.

3. **Compile findings** and evidence IDs from inspections.

4. **Submit report** with approve or request_changes decision based on findings.

## Retrieved Lessons
- **conditional-check-application-based-on-public-attributes**: Confirmed that Check C applies when settlement_channel is direct, Check E applies when data_access is personal, and Check F applies when onsite_service is true.
- **conditional-check-applicability-rules**: Confirmed that Check A is always required, and Check B may be required when data_access is personal (requires inspection).
- **multi-select-pr09-r06**: Confirmed that Check D applies only when settlement_channel is platform (not needed here).

## Execution Checklist
1. **Identify applicable checks** based on current attributes:
   - Check A: Always required (execute)
   - Check B: data_access is personal (execute)
   - Check C: settlement_channel is direct (execute)
   - Check D: settlement_channel is not platform (skip)
   - Check E: data_access is personal (execute)
   - Check F: onsite_service is true (execute)

2. **Execute inspect()** for each applicable check (A, B, C, E, F) using the current application ID ("P1").

3. **Compile findings** and evidence IDs from each inspection.

4. **Submit report**:
   - Include all applicable checks (A, B, C, E, F) with their findings and evidence IDs.
   - Use `approve` if all findings are "consistent"; use `request_changes` if any finding is defective.

## Cautions
- **Attribute-based rules**: Do not assume always/never rules from single trajectories; validate with multiple applications.
- **Check B dependency**: Although data_access is personal, Check B's applicability may depend on other attributes (e.g., supplier_tier). Must inspect to confirm.
- **Material validity**: A defective finding (e.g., "subject_identity_mismatch") still requires the check to be included in the report.
- **Budget constraints**: Reserve one call for final submission; avoid redundant inspections.

Current observations and environment feedback always override this skill.