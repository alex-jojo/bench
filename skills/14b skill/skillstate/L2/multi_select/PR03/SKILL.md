# Applicable Checks

- **A** — Always include.

- **B** — Include if data_access != 'none' || onsite_service. Skip if data_access == 'none' && !onsite_service.

- **C** — Include if settlement_region == 'overseas' && settlement_channel == 'direct'. Always skip.

- **D** — When settlement_channel == 'platform', Include D: Platform payment authorization, observed effect of executing the action is applicable (reward=1) as per buckets PR03-008 and confirmed by case outcomes where settlement_channel=platform triggered check D with reward=1. When settlement_channel != 'platform', Skip D: Platform payment authorization, observed effect of executing the action is inapplicable (reward=0) as per bucket PR03-002 and confirmed by cases where settlement_channel was not platform and check D was not required.

- **E** — When data_access is 'none', Skip E, observed reward 0 (check not required) in all cases where data_access was 'none' (e.g., S1, S10, S12, S13, S14, S15). Confirmed by PR03-003 and PR03-009. When data_access is 'anonymous' or 'personal', Include E, observed reward 1 (check required) in all cases where data_access was 'anonymous' or 'personal' (e.g., S3, S4, S5, S6, S7, S8, S9, S11, S12, S13, S14, S15). Confirmed by PR03-009.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
