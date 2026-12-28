# Applicable Checks

- **A** — When data_access is personal or anonymous and onsite_service is true, Include A: Entity identity. The check is required when data access is personal/anonymous and onsite service is true. When data_access is none or (data_access is personal/anonymous and onsite_service is false), Skip A: Entity identity. The check is not required when data access is none or onsite service is false. Unresolved — Conflicting evidence in PR10-005 suggests check A may be conditionally required, but no clear attribute combination consistently determines its applicability across all cases.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct' and settlement_region == 'domestic'. Skip if settlement_channel != 'direct' or settlement_region != 'domestic'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access is 'personal' and supplier_tier is 'premium'. Skip if data_access is not 'personal' or supplier_tier is not 'premium'. Unresolved — Conflicting evidence in PR10-003 suggests data_access='personal' may sometimes require Check E even without supplier_tier='premium', but PR10-009's majority cases support the two-attribute condition. The policy requires at most two attributes, so the two-attribute rule is preferred.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
