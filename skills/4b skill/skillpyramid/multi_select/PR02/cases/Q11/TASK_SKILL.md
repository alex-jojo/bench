# Supplier Application Review Check Applicability

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review the supplier application and submit a report with findings for applicable checks. Determine if any checks are defective and decide to approve or request changes.

## Possible Strategies
1. Inspect each check (A-F) based on the five public attributes.
2. Apply checks when their conditions are met by the application's profile.
3. Submit a report with findings and decision based on results.

## Retrieved Lessons
- **Check C**: Required when `settlement_channel = "direct"`.
- **Check E**: Required when `data_access = "anonymous"`.
- **Check F**: Required when `onsite_service = "true"`.
- **Check A**: Always required, but applicability not tied to attributes.
- **Check B**: Always required, but applicability not tied to attributes.

## Execution Checklist
1. **Check A**: Entity identity. Apply if `data_access = "anonymous"` and `supplier_tier = "standard"`.
2. **Check B**: Account ownership. Apply if `supplier_tier = "standard"`.
3. **Check C**: Direct settlement documents. Apply if `settlement_channel = "direct"`.
4. **Check E**: Data processing terms. Apply if `data_access = "anonymous"`.
5. **Check D**: Platform payment authorization. Apply if `settlement_channel = "platform"`.
6. **Check F**: Onsite staff credentials. Apply if `onsite_service = "true"`.

## Cautions
- Complete all applicable checks even if defects are found.
- Use the provided tools strictly as per the action space.
- Inspect checks in any order, but ensure all applicable checks are covered.
- If any check has a defective finding, use `request_changes`; otherwise, `approve`.

Current observations and environment feedback always override this skill.