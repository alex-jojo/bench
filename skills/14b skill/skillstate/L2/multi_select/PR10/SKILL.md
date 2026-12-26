# Applicable Checks

- **A** — Include A: Entity identity.

- **B** — When supplier_tier == 'premium', Include B, applicable when supplier tier is premium as per training data. When supplier_tier != 'premium', Skip B, not required for non-premium tiers based on training data.

- **C** — When settlement_region is 'domestic' and settlement_channel is 'direct', Include C, observed effect: check applies and requires document validity verification. When settlement_region is 'overseas' or settlement_channel is 'platform', Skip C, observed effect: check does not apply.

- **D** — Include if settlement_channel == platform. Skip if settlement_channel == direct.

- **E** — When data_access == 'personal', Include E, observed effect: Check E is required when data_access is 'personal' as it verifies presence of purpose limitations, access controls, and deletion terms. Supported by buckets PR10-009 (reward 1 in all 7 cases with data_access 'personal') and case_outcomes R02, R03, R13, R18 where data_access was 'personal' and check E was included in reports. When data_access != 'personal', Skip E, observed effect: Check E is not required when data_access is 'none' or 'anonymous'. Supported by buckets PR10-003 (reward 0 in cases with data_access 'anonymous'/'none') and case_outcomes R04, R14, R19 where data_access was not 'personal' and check E was absent from reports.

- **F** — When onsite_service is true, Include F: Onsite staff credentials. When onsite_service is false, Skip F: Onsite staff credentials.
