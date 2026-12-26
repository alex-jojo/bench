# Applicable Checks

- **A** — Always include. Skip if never.

- **B** — Always include. Skip if never.

- **C** — When settlement_channel == 'direct' && settlement_region == 'domestic', Include C, observed reward 1 for applicable checks in cases R01, R06, R11, R13, R17, R20 where both conditions were met and check was required. When settlement_channel != 'direct' || settlement_region != 'domestic', Skip C, observed reward 0 in cases R01, R06, R11, R13, R17, R20 where check was not required when conditions not met.

- **D** — When settlement_channel == 'platform', Include D: Platform payment authorization. When settlement_channel != 'platform', Skip D: Platform payment authorization. Unresolved — T12 contradicts the rule by showing a reward of 0 when settlement_channel is 'platform' and data_access is 'anonymous'

- **E** — When data_access == 'none', Skip E: Data processing terms. When data_access in ['personal', 'anonymous'], Include E: Data processing terms.

- **F** — When onsite_service is true, Include F: Onsite staff credentials. The check is applicable when the application's onsite_service is true, as observed in all cases where onsite_service was true, the check was required (reward 1). This is supported by buckets PR11-010 and case outcomes R02, R03, R12, R15, R17, R18, R20. When onsite_service is false, Skip F: Onsite staff credentials. The check is not applicable when onsite_service is false, as seen in cases where onsite_service was false, the check was not included (reward 0). This is supported by buckets PR11-004 and case outcomes R01, R04, R06, R07, R08, R09, R11, R16, R19.
