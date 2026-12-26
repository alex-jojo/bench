# Applicable Checks

- **A** — Always include. Skip if never.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct' && settlement_region == 'domestic'. Skip if settlement_channel == 'direct' && settlement_region == 'overseas'. Unresolved — No cases where settlement_channel is 'platform' and check C applicability is determined.

- **D** — When settlement_channel == 'platform' and settlement_region == 'domestic', Include D: Platform payment authorization, finding: consistent or defective based on inspection. When settlement_channel != 'platform' or settlement_region != 'domestic', Skip D: Platform payment authorization.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if application.profile.onsite_service == true. Skip if application.profile.onsite_service == false.
