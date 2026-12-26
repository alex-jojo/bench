

# Supplier Application Review Skill

## Application Procedure
1. **Evaluate Attributes**: Determine the current application's values for `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Select Applicable Checks**:
   - Always inspect **Check A** (Entity Identity) and **Check B** (Account Ownership).
   - Inspect **Check C** (Direct Settlement Documents) if `settlement_channel == "direct"` **and** `settlement_region == "domestic"`.
   - Inspect **Check D** (Platform Payment Authorization) if `settlement_channel == "platform"`.
   - Inspect **Check E** (Data Processing Terms) if `data_access == "personal"`.
   - Inspect **Check F** (Onsite Staff Credentials) if `onsite_service == true`.
3. **Inspect Checks**: Use `inspect(application_id, check_id)` for each applicable check, prioritizing checks with clear rules (e.g., A, B, D, E, F).
4. **Submit Report**: After inspecting all applicable checks, use `submit_report(application_id, report)` with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Conditional Rules
- **Check A (Entity Identity)**: Always required. No attribute dependency observed (R01, R06, R09, R10, R14, R16, R20).
- **Check B (Account Ownership)**: Required if `supplier_tier == "premium"` (R06) or always required (R01, R09, R10, R14, R16, R20). Conflicts remain unresolved.
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"` **and** `settlement_region == "domestic"` (R04, R09, R10, R16). Not applicable for `settlement_channel == "platform"` (R08).
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"` (R06, R08, R10, R16). Conflicts with R07 (reward 0 for `settlement_channel == "platform"`).
- **Check E (Data Processing Terms)**: Required if `data_access == "personal"` (R01, R09, R10, R16). Not applicable for `data_access == "none"` (R07, R11).
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true` (R01, R04, R09, R10, R16). Not applicable for `onsite_service == false` (R08, R11).

## Unresolved Cases
- **Check B**: Conflicting rules between `supplier_tier == "premium"` (R06) and "always required" (R01, R09, R10, R14, R16, R20). No evidence for `supplier_tier == "standard"`.
- **Check D**: Reward 0 for `settlement_channel == "platform"` in R07, suggesting dependency on unobserved attributes (e.g., `data_access` or `settlement_region`).
- **Check E**: Reward 0 for `data_access == "none"` (R07, R11), but no evidence for `data_access == "anonymous"` or `data_access == "personal"` in other cases.
- **Check F**: Conflicting rules between `onsite_service == true` (R01, R04, R09, R10, R16) and "always required" (R01, R09, R10, R14, R16, R20). No evidence for `onsite_service == false`.

## Output Requirements
- **Report Format**: Include all applicable checks with `check_id`, `finding`, and `evidence_id` from inspections.
- **Decision Logic**: Use `approve` if all applicable checks are consistent. Use `request_changes` if any applicable check has a defective finding (e.g., missing terms in Check E, invalid credentials in Check A).
- **Termination**: Submit the report on the 12th call or when all applicable checks are completed, even after finding defects.

## Notes
- **Conflicts**: Some rules (e.g., Check B, D, E, F) have conflicting conditions based on observed trajectories. Further data is required to resolve these.
- **Generalization**: Rules are inferred from observed cases and may not apply universally. Always validate against the current application's attributes.
- **Defective Material**: A defective finding (e.g., invalid credentials, mismatched IDs) does not affect applicability but impacts the decision to approve or request changes.

This skill synthesizes all provided rules, prioritizes clear conditions, and highlights unresolved conflicts to guide agents in new tasks.