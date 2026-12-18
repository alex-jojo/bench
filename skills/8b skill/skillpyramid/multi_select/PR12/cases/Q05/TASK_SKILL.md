# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application by inspecting applicable checks based on attribute combinations and submit a decision (approve or request_changes) using policy-driven criteria.

## Possible Strategies
1. Identify applicable checks using attribute combinations from the current application profile.
2. Inspect required materials for each applicable check using the `inspect` tool.
3. Compile findings with evidence IDs from inspections.
4. Submit a report with all applicable checks and a decision based on findings.

## Retrieved Lessons
- **Check A (Entity identity)**: Required for premium-tier suppliers (R10, R17).
- **Check B (Account ownership)**: Required for premium-tier suppliers (R10, R17).
- **Check F (Onsite staff credentials)**: Required when onsite_service is true (R15, R17).
- **Check E (Data processing terms)**: Required when data_access is personal (R07, R10) or anonymous (R15).
- **Check C/D**: Dependent on settlement_channel and region (R18, R10).

## Execution Checklist
1. **Determine Applicable Checks**:
   - **Check A**: `supplier_tier == "premium"` → Apply.
   - **Check B**: `supplier_tier == "premium"` → Apply.
   - **Check F**: `onsite_service == true` → Apply.
   - **Check E**: `data_access == "personal"` or `data_access == "anonymous"` → Not applicable (data_access is "none").
   - **Check C/D**: `settlement_channel == "direct"` or `platform` → Not applicable (region is "overseas" per R18).

2. **Inspect Materials**:
   - Call `inspect("P1", "A")` to verify entity identity.
   - Call `inspect("P1", "B")` to verify account ownership.
   - Call `inspect("P1", "F")` to verify onsite staff credentials.

3. **Compile Findings**:
   - Use findings from inspections (e.g., "consistent", "subject_identity_mismatch").
   - Record evidence IDs from each inspection.

4. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs.
   - Use `approve` if no defective findings; otherwise, use `request_changes`.

## Cautions
- **Attribute Conflicts**: Some checks (e.g., Check F) may have conflicting rules across trajectories (R18 vs. R15). Prioritize rules from higher-relevance skills (e.g., R15).
- **Policy Consistency**: Ensure checks align with the fixed policy, even if historical records show variability.
- **Material Defects**: If any check has a defective finding (e.g., "onsite_qualification_invalid"), use `request_changes` but complete all applicable checks.

Current observations and environment feedback always override this skill.