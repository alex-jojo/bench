

**Check Applicability Rules**

- **Check A** (Entity identity): Always required.
- **Check B** (Account ownership): Always required.
- **Check C** (Direct settlement documents): Required if `settlement_channel == "direct"`.
- **Check D** (Platform payment authorization): Required if `settlement_channel == "platform"`.
- **Check E** (Data processing terms): Required if `data_access == "personal"`.
- **Check F** (Onsite staff credentials): Required if `onsite_service == true` AND `supplier_tier == "premium"`.

**Submission Requirements**

1. Include all applicable checks in the report (as determined by above rules)
2. Use `request_changes` if any applicable check has a defective finding
3. Complete all applicable checks before submission, even if defects are found
4. Each check must be included exactly once with its finding and evidence ID

**Decision Logic**

- `approve` only if all applicable checks have non-defective findings
- `request_changes` if any applicable check has a defective finding (e.g., "onsite_qualification_invalid")

**State Transition Rules**

- When `settlement_channel` changes from direct to platform:
  - Check C becomes inapplicable
  - Check D becomes applicable
- When `onsite_service` becomes true:
  - Check F becomes applicable (requires `supplier_tier == "premium"`)
- When `data_access` becomes personal:
  - Check E becomes applicable
