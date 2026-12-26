

```markdown
# Supplier Application Review Skill (PR07)

## Application Procedure
1. **Extract Attributes**: Retrieve `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Select Applicable Checks**: Use the conditional rules below to determine which checks apply.
3. **Inspect Checks**: Use `inspect(application_id, check_id)` for each applicable check. Collect findings and evidence IDs from successful inspections.
4. **Submit Report**: Call `submit_report` with all applicable checks, their findings, and evidence IDs. Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.

---

## Conditional Rules for Applicability

### Always Required Checks
- **Check A (Entity Identity)**: Always required.  
  - **Unresolved**: No attribute dependencies observed, but policy requires at most two attributes. Further testing needed.

### Conditional Checks
- **Check B (Account Ownership)**: Required if `supplier_tier == "premium"` or `settlement_region == "domestic"`.  
  - **Evidence**: Confirmed for `premium` tier (R01, R03) and `domestic` region (R04).  
  - **Unresolved**: Could depend on other attributes (e.g., `data_access`), but no evidence.

- **Check C (Direct Settlement Documents)**: Required if `settlement_channel == "direct"`.  
  - **Evidence**: Confirmed in R01, R02, R03, R06.  
  - **Ruled Out**: Not applicable for `settlement_channel == "platform"` (R02, R04).

- **Check D (Platform Payment Authorization)**: Required if `settlement_channel == "platform"`.  
  - **Evidence**: Confirmed in R01, R04, R07, R12.  
  - **Ruled Out**: Not applicable for `settlement_channel == "direct"` (R02, R03).

- **Check E (Data Processing Terms)**: Required if `data_access != "none"` (i.e., "anonymous" or "personal").  
  - **Evidence**: Confirmed for `data_access == "anonymous"` (R05, R09) and `data_access == "personal"` (R09).  
  - **Unresolved**: No evidence for `data_access == "none"`.

- **Check F (Onsite Staff Credentials)**: Required if `onsite_service == true`.  
  - **Evidence**: Confirmed in R01, R03, R07, R12.  
  - **Ruled Out**: Not applicable for `onsite_service == false` (R02, R04).

---

## Unresolved Cases
1. **Check A and B**: May depend on attributes not observed (e.g., `supplier_tier`, `settlement_region`).  
2. **Check E**: Applicability for `data_access == "none"` requires validation.  
3. **Check C and D**: Conflicting evidence may exist for other attribute combinations (e.g., `settlement_channel == "direct"` with `settlement_region`).  
4. **Check B**: Could be always required, but no evidence for `standard` tier.  

---

## Key Considerations
- **Material Validity**: Defective findings (e.g., mismatched credentials) do not affect applicability but may trigger `request_changes`.  
- **Budget Constraints**: Use 12 tool calls efficiently, prioritizing checks with confirmed rules.  
- **Defective Material**: A defective material (e.g., invalid certificate) does not invalidate the check’s applicability.  

---

## Example Report Format
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "inconsistent", "evidence_id": "V2"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "request_changes"
}
```

---

## Citations
- **Confirmed Rules**: R01, R02, R03, R04, R07, R12, R15.  
- **Unresolved Cases**: R05, R09, R10, R16, R17, R18, R20.  

This skill is provisional and requires validation with additional trajectories to resolve unresolved dependencies.
```