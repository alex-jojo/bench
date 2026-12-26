

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.
2. **Inspect Applicable Checks**:
   - Check A (Entity Identity): Always required (no attribute dependency confirmed).
   - Check B (Account Ownership): Required if `supplier_tier == "standard"` or `supplier_tier == "premium"` (conflicting evidence; rule depends on tier).
   - Check C (Direct Settlement Documents): Required if `settlement_channel == "direct"`.
   - Check D (Platform Payment Authorization): Required if `settlement_channel == "platform"`.
   - Check E (Data Processing Terms): Required if `data_access != "none"` (i.e., `data_access == "anonymous"` or `data_access == "personal"`).
   - Check F (Onsite Staff Credentials): Required if `onsite_service == true`.
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.

## Conditional Rules
- **Check A**: Always applicable (confirmed in multiple trajectories). No attribute dependency explicitly tied to this check.
- **Check B**: 
  - Applicable when `supplier_tier == "standard"` (confirmed in R01, R03, R04, R10, R13, R14, R15, R17).
  - Applicable when `supplier_tier == "premium"` (confirmed in R03, R09, R14, R15, R16, R17).
  - **Conflict**: Some sources suggest it is always required (R02, R05, R06, R10, R13, R17). This rule is provisional and may depend on tier, but no evidence confirms this for other tiers.
- **Check C**: 
  - Applicable when `settlement_channel == "direct"` (confirmed in R02, R04, R05, R06, R08, R10, R11, R14, R16, R19).
  - **Conflict**: In R08, R14, R19, it was inapplicable for `settlement_channel == "platform"` (reward 0).
- **Check D**: 
  - Applicable when `settlement_channel == "platform"` (confirmed in R05, R08, R14, R16, R19).
  - **Conflict**: In R08, R14, R19, it was inapplicable for `settlement_channel == "direct"` (reward 0).
- **Check E**: 
  - Applicable when `data_access != "none"` (confirmed in R01, R03, R05, R08, R10, R14, R15, R16, R19).
  - **Conflict**: In R03, R05, R14, R15, R16, R19, it was applicable for `data_access == "anonymous"` or `data_access == "personal"` (reward 1).
- **Check F**: 
  - Applicable when `onsite_service == true` (confirmed in R01, R02, R03, R04, R05, R06, R08, R10, R13, R14, R15, R16, R17, R19).
  - **Conflict**: In R01, R03, R14, R19, it was inapplicable for `onsite_service == false` (reward 0).

## Unresolved Cases
- **Check A**: While always required in some sources, no evidence confirms dependency on attributes like `supplier_tier` or `settlement_region`. May require inspection regardless of attributes.
- **Check B**: Conflicting evidence suggests it may depend on tier (standard/premium) or be always required. No evidence confirms this for other tiers.
- **Check C and D**: Applicability rules are confirmed for direct/platform channels, but no evidence confirms dependencies on other attributes (e.g., `settlement_region`).
- **Check E**: Conflicting evidence suggests it may apply to `data_access == "anonymous"`, `data_access == "personal"`, or all non-"none" values. No evidence confirms this for other data access types.
- **Check F**: Conflicting evidence suggests it may depend on `onsite_service` or be always required. No evidence confirms this for other values.

## Notes
- A single example (e.g., R01) cannot establish universal rules. Rules are based on observed conditions in the provided trajectories.
- Policy states checks depend on at most two of the five public attributes. Some checks (e.g., B) may depend on attributes not explicitly listed (e.g., entity IDs), which is an unresolved case.
- Failed submissions are evidence against the outcome for the observed case but do not invalidate the rule unless confirmed by additional data.
```