

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect checks based on attributes**:
   - **Check C (Direct settlement documents)** if `settlement_channel == "direct"`.
   - **Check D (Platform payment authorization)** if `settlement_channel == "platform"`.
   - **Check E (Data processing terms)** if `data_access != "none"`.
   - **Check F (Onsite staff credentials)** if `onsite_service == true`.
   - **Check B (Account ownership)** if `supplier_tier == "standard"` or `supplier_tier == "premium"`.
   - **Check A (Entity identity)** if `applicant_name == credential_name` or `supplier_tier == "premium"`.

2. **Submit findings**:
   - Include all applicable checks with their findings and evidence IDs.
   - Use `request_changes` if any applicable check has a defective finding (e.g., mismatch, invalid credentials).
   - Complete all applicable checks regardless of defects.

3. **Decision**:
   - Use `approve` if all applicable checks are consistent.
   - Use `request_changes` if any defective finding is detected.

## Conditional Rules
- **Check C (Direct settlement documents)**:
  - **Applicable** if `settlement_channel == "direct"`.
  - **Inapplicable** if `settlement_channel == "platform"` (confirmed in multiple trajectories).

- **Check D (Platform payment authorization)**:
  - **Applicable** if `settlement_channel == "platform"`.
  - **Inapplicable** if `settlement_channel == "direct"` (confirmed in multiple trajectories).

- **Check E (Data processing terms)**:
  - **Applicable** if `data_access == "anonymous"` or `data_access == "personal"`.
  - **Inapplicable** if `data_access == "none"` (confirmed in multiple trajectories).

- **Check F (Onsite staff credentials)**:
  - **Applicable** if `onsite_service == true`.
  - **Inapplicable** if `onsite_service == false` (confirmed in multiple trajectories).

- **Check B (Account ownership)**:
  - **Applicable** if `supplier_tier == "standard"` or `supplier_tier == "premium"`.
  - **Unresolved**: No clear dependency on other attributes (e.g., `settlement_region`).

- **Check A (Entity identity)**:
  - **Applicable** if `applicant_name == credential_name` or `supplier_tier == "premium"`.
  - **Unresolved**: Could depend on unobserved attributes (e.g., `settlement_region`).

## Unresolved Cases
- **Check A**: Applicability may depend on `settlement_region` or `supplier_tier`, but no evidence confirms this.
- **Check B**: Applicability may depend on `settlement_region` or `data_access`, but no evidence confirms this.
- **Check C and D**: Applicability is confirmed by `settlement_channel`, but interactions with `settlement_region` remain untested.
- **Check E**: Applicability is confirmed by `data_access`, but dependency on `supplier_tier` is untested.
- **Check F**: Applicability is confirmed by `onsite_service`, but interactions with `data_access` remain untested.

## Notes
- **Material Defects**: A defective finding (e.g., `subject_identity_mismatch`) does not invalidate applicability.
- **Tool Call Budget**: Reserve one call for submission; use 12 calls efficiently.
- **Policy Consistency**: The policy is fixed across applications, but some rules remain provisional due to limited data.

## Cited Evidence
- **Check C**: Trajectory R01 (reward 1), R04 (reward 1), R12 (reward 0).
- **Check D**: Trajectory R01 (reward 1), R04 (reward 0), R12 (reward 0).
- **Check E**: Trajectory R01 (reward 1), R04 (reward 1), R12 (reward 1).
- **Check F**: Trajectory R01 (reward 0), R04 (reward 0), R12 (reward 0).
- **Check B**: Trajectory R01 (reward 1), R02 (reward 1), R12 (reward 1).
- **Check A**: Trajectory R01 (reward 1), R02 (reward 1), R12 (reward 1).

This skill synthesizes rules from multiple trajectories, prioritizing confirmed conditions while noting unresolved dependencies. Agents should follow the procedure, inspect applicable checks, and handle defects as specified.
```