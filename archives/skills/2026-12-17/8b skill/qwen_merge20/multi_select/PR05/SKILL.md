

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect Checks Based on Attributes**:
   - Use the following rules to determine applicable checks.
   - Always inspect **Check A** (Entity Identity) regardless of attributes.
   - Inspect **Check B** (Account Ownership) if `supplier_tier == "premium"` or `supplier_tier == "standard"`.
   - Inspect **Check C** (Direct Settlement Documents) if `settlement_channel == "direct"`.
   - Inspect **Check D** (Platform Payment Authorization) if `settlement_channel == "platform"`.
   - Inspect **Check E** (Data Processing Terms) if `data_access == "personal"` or `data_access == "anonymous"`.
   - Inspect **Check F** (Onsite Staff Credentials) if `onsite_service == true`.

2. **Submit Report**:
   - Include **only applicable checks** with their findings and evidence IDs from the first successful inspection.
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.
   - Reserve one call for `submit_report` to avoid budget exhaustion.

## Conditional Rules
### Check A (Entity Identity)
- **Always required** (no attribute dependency observed).
- **Evidence**: Reward 1 in multiple trajectories (R01–R20) for consistent applicant-credential name matches.
- **Unresolved**: Could depend on untested attributes (e.g., `settlement_region`, `supplier_tier`).

### Check B (Account Ownership)
- **Required if**: `supplier_tier == "premium"` or `supplier_tier == "standard"`.
- **Evidence**: Reward 1 in R01 (premium), R02 (premium), R03 (premium), R05 (standard), R10 (standard), R12 (standard), R14 (standard), R15 (standard), R18 (standard), R20 (standard).
- **Unresolved**: No evidence for `supplier_tier == "premium"` in R01–R03, R05–R07, R10–R12, R14–R18, R20.

### Check C (Direct Settlement Documents)
- **Required if**: `settlement_channel == "direct"`.
- **Evidence**: Reward 1 in R02 (direct), R03 (direct), R04 (direct), R08 (direct), R10 (direct), R12 (direct), R14 (direct), R15 (direct), R18 (direct), R20 (direct).
- **Unresolved**: No evidence for `settlement_channel == "platform"` (reward 0 in R01, R03, R05, R07, R11, R12, R13, R16).

### Check D (Platform Payment Authorization)
- **Required if**: `settlement_channel == "platform"`.
- **Evidence**: Reward 1 in R01 (platform), R03 (platform), R05 (platform), R07 (platform), R11 (platform), R12 (platform), R14 (platform), R16 (platform), R18 (platform), R20 (platform).
- **Unresolved**: No evidence for `settlement_channel == "direct"` (reward 0 in R02, R03, R04, R08, R10, R12, R14, R15, R18, R20).

### Check E (Data Processing Terms)
- **Required if**: `data_access == "personal"` or `data_access == "anonymous"`.
- **Evidence**: Reward 1 in R02 (personal), R03 (personal), R05 (personal), R07 (personal), R09 (personal), R10 (personal), R12 (personal), R14 (personal), R15 (personal), R16 (personal), R18 (personal), R20 (personal).
- **Unresolved**: No evidence for `data_access == "none"` (reward 0 in R01, R04, R06, R08, R11, R13, R17).

### Check F (Onsite Staff Credentials)
- **Required if**: `onsite_service == true`.
- **Evidence**: Reward 1 in R05 (true), R07 (true), R09 (true), R10 (true), R12 (true), R14 (true), R15 (true), R16 (true), R18 (true), R20 (true).
- **Unresolved**: No evidence for `onsite_service == false` (reward 0 in R01, R02, R03, R04, R06, R08, R11, R13, R17).

## Unresolved Cases
- **Check A**: No evidence of attribute dependency, but policy allows exceptions.
- **Check B**: Rules for `supplier_tier == "premium"` and `standard` remain untested in some trajectories.
- **Check C**: Requires testing on `settlement_channel == "platform"` to confirm inapplicability.
- **Check D**: Requires testing on `settlement_channel == "direct"` to confirm inapplicability.
- **Check E**: Requires testing on `data_access == "none"` to confirm inapplicability.
- **Check F**: Requires testing on `onsite_service == false` to confirm inapplicability.

## Citations
- **Trajectory R01–R20**: Observations confirm applicability for checks A, B, C, D, E, F based on observed attributes.
- **Policy**: Each check depends on at most two attributes, independent of material quality or order.

This skill is based on observed patterns in trajectories R01–R20 and does not assume untested conditions. Unresolved cases require further data for validation.
```