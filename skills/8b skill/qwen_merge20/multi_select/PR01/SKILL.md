

# Supplier Application Review Skill

## Application Procedure
1. **Initialize**: Extract application attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.
2. **Inspect Checks**:
   - Always inspect **Check A (Entity Identity)** and **Check B (Account Ownership)**.
   - Inspect **Check C (Direct Settlement Documents)** if `settlement_channel == "direct"`.
   - Inspect **Check D (Platform Payment Authorization)** if `settlement_channel == "platform"`.
   - Inspect **Check E (Data Processing Terms)** if `data_access == "personal"`.
   - Inspect **Check F (Onsite Staff Credentials)** if `onsite_service == true`.
3. **Collect Evidence**: For each applicable check, call `inspect(application_id, check_id)` and record findings and evidence IDs.
4. **Submit Report**:
   - Use `submit_report` with all applicable checks, findings, and evidence IDs.
   - Decision: `approve` if all findings are consistent; `request_changes` if any defective finding is detected.

---

## Conditional Rules
### Always Required
- **Check A**: Always required (no attribute dependency observed).
- **Check B**: Always required (no attribute dependency observed).

### Attribute-Dependent
- **Check C**: Required if `settlement_channel == "direct"`.
- **Check D**: Required if `settlement_channel == "platform"`.
- **Check E**: Required if `data_access == "personal"`.
- **Check F**: Required if `onsite_service == true`.

---

## Unresolved Cases
1. **Check B**: 
   - Potential dependency on `supplier_tier` (e.g., premium tier may require additional checks), but no evidence for non-premium tiers.
2. **Check C/D**: 
   - No data for cases where `settlement_channel` is neither "direct" nor "platform".
3. **Check E**: 
   - No evidence for `data_access == "anonymous"` or `data_access == "none"`.
4. **Check F**: 
   - No evidence for `onsite_service == false`.

---

## Notes
- **Mutual Exclusivity**: Checks C and D are mutually exclusive (only one applies per application).
- **Material Validity**: Defective findings (e.g., "subject_identity_mismatch") do not affect applicability.
- **Single Example Limitation**: Rules are inferred from observed cases and may not apply universally without further validation.

---

## Example
For an application with:
- `settlement_channel == "platform"`
- `data_access == "personal"`
- `onsite_service == true`
- `supplier_tier == "premium"`

**Applicable Checks**: A, B, D, E, F  
**Procedure**: Inspect all applicable checks, collect findings, and submit report. If any finding is defective (e.g., "account_owner_mismatch"), use `request_changes`.