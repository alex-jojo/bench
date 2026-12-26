

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect Checks Based on Attributes**:
   - **Always Required**: Inspect **Check A** (Entity Identity) and **Check B** (Account Ownership) unconditionally.
   - **Conditional on Attributes**:
     - **Check C**: If `settlement_channel == "direct"`.
     - **Check D**: If `settlement_channel == "platform"`.
     - **Check E**: If `data_access == "personal"`.
     - **Check F**: If `onsite_service == true`.
2. **Submit Report**:
   - Include all applicable checks with findings and evidence IDs from inspections.
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.
3. **Handle Defective Material**:
   - Continue inspecting remaining checks even after finding a defect. Use `request_changes` if any defective findings are detected.

## Conditional Rules
### Check A (Entity Identity)
- **Always Required**: No attribute dependency observed in most trajectories (R01, R02, R03, R04, R05, R07, R09, R10, R11, R12, R13, R14, R15, R16, R18, R19).
- **Conditional Dependencies**:
  - May depend on `data_access == "none"` (R20) or `supplier_tier == "standard"` (R08, R09).
- **Unresolved**: Conflicts exist between "always required" and attribute-based rules. Further data is needed to resolve.

### Check B (Account Ownership)
- **Always Required**: No attribute dependency observed in most trajectories (R01, R02, R03, R07, R09, R10, R12, R13, R14, R16, R18, R19).
- **Conditional Dependencies**:
  - May depend on `supplier_tier == "premium"` (R01, R05, R08, R17) or `entity_id_match` (R01, R06, R08, R18).
- **Unresolved**: Conflicts exist between "always required" and attribute-based rules. Further data is needed to resolve.

### Check C (Direct Settlement Documents)
- **Applicable**: If `settlement_channel == "direct"` (R02, R03, R04, R05, R07, R08, R10, R11, R12, R13, R14, R15, R16, R18, R19).
- **Inapplicable**: If `settlement_channel == "platform"` (R03, R04, R08, R10, R12, R13, R14, R15, R16, R18, R19).

### Check D (Platform Payment Authorization)
- **Applicable**: If `settlement_channel == "platform"` (R01, R02, R05, R06, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19).
- **Inapplicable**: If `settlement_channel == "direct"` (R03, R04, R08, R10, R12, R13, R14, R15, R16, R18, R19).

### Check E (Data Processing Terms)
- **Applicable**: If `data_access == "personal"` (R02, R03, R06, R08, R09, R10, R11, R12, R13, R14, R15, R16, R18, R19).
- **Inapplicable**: If `data_access == "none"` or `data_access == "anonymous"` (R02, R06, R08, R10, R12, R13, R14, R15, R16, R18, R19).

### Check F (Onsite Staff Credentials)
- **Applicable**: If `onsite_service == true` (R01, R02, R03, R05, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19).
- **Inapplicable**: If `onsite_service == false` (R03, R04, R08, R10, R12, R13, R14, R15, R16, R18, R19).

## Unresolved Cases
- **Check A**: Conflicts between "always required" and dependencies on `data_access` or `supplier_tier`.
- **Check B**: Conflicts between "always required" and dependencies on `supplier_tier` or `entity_id_match`.
- **Check C, D, E, F**: Clear rules based on `settlement_channel`, `data_access`, and `onsite_service`, but no evidence for other combinations (e.g., `settlement_region`).
- **Supplier Tier**: No clear dependency on `supplier_tier` for most checks, except Check B and A in some cases.

## Notes
- **Defective Material**: A defective finding (e.g., "subject_identity_mismatch") does not invalidate applicability but may require `request_changes`.
- **Tool Call Budget**: Use 12 calls for inspections and submission. Prioritize checks with clear rules (C, D, E, F) before ambiguous ones (A, B).
- **Policy Constraints**: Each check depends on at most two attributes. No dependency on material quality, IDs, or other checks.
```