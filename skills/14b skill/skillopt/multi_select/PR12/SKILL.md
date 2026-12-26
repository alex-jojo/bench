

**Check Applicability Rules**
- **A**: Always applicable
- **B**: Always applicable
- **C**: `settlement_channel == 'direct'` **and** `data_access == 'none'`
- **D**: `settlement_channel == 'platform'` **and** `data_access == 'personal'`
- **E**: `data_access != 'none'`
- **F**: `onsite_service == true` **and** `supplier_tier == 'premium'`

**Submission Requirements**
- Include **all applicable checks** (based on above rules) in the report.
- Use `request_changes` if **any applicable check** has a defective finding.
- Exclude **uninspected checks** (no reward label).

**Observation Validation**
- Reward=1 confirms applicability (e.g., Check E applies when data_access is anonymous/personal).
- Reward=0 confirms inapplicability (e.g., Check C=0 when settlement_channel≠direct or data_access≠none).
- Uninspected checks (no reward) must be excluded.
