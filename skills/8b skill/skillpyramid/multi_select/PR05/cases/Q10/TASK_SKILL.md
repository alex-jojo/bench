# Supplier Application Review Skill

This skill provides a reusable framework for reviewing supplier applications by determining applicable checks based on attribute combinations, inspecting required materials, and submitting a decision. The agent must adapt this framework to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks using attribute-based rules, inspecting required materials, and submitting a review decision (approve/request_changes) based on findings.

## Possible Strategies
1. Determine applicable checks using the five public attributes: settlement_channel, data_access, supplier_tier, onsite_service, and settlement_region.
2. Inspect each applicable check using the inspect tool to collect findings and evidence IDs.
3. Compile findings into a report, using request_changes if any check has a defective finding, or approve if all applicable checks pass.

## Retrieved Lessons
- **Attribute-based applicability**: Use the five public attributes to determine which checks (A-F) apply, following the policy of at most two attribute dependencies per check.
- **Check execution order**: Inspect checks in any order but ensure all applicable checks are completed before submission.
- **Defective material handling**: If any check has a defective finding, use request_changes but continue inspecting remaining checks.

## Execution Checklist
1. **Determine Applicable Checks**:
   - Use the five attributes to identify which checks apply. For example:
     - **Check C (Direct settlement documents)**: settlement_channel is "direct".
     - **Check E (Data processing terms)**: data_access is "personal".
     - **Check F (Onsite staff credentials)**: onsite_service is "true".
     - **Check A (Entity identity)**: Always required for credential verification.
     - **Check B (Account ownership)**: Required if the application involves entity ID validation.
     - **Check D (Platform payment authorization)**: Required if settlement_channel is "platform".

2. **Inspect Applicable Checks**:
   - For each applicable check, call `inspect("P1", "<check_id>")` to retrieve findings and evidence IDs.
   - Example: `inspect("P1", "C")` for direct settlement documents.

3. **Collect Findings**:
   - Record the `finding` (e.g., "consistent", "direct_settlement_material_invalid") and `evidence_id` from each inspection.

4. **Submit Report**:
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})` after inspecting all applicable checks.
   - Example report structure: