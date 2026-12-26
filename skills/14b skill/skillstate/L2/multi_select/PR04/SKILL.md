# Applicable Checks

- **A** — Always include.

- **B** — Include B, applicable when both applicant and account owner entity IDs are present in the application. Skip if never.

- **C** — When settlement_region == 'overseas' && settlement_channel == 'direct', Include C, observed effect: reward 1 (applicable). Skip C, observed effect: reward 0 (inapplicable).

- **D** — Include if settlement_channel == 'platform' && settlement_region == 'overseas'. Always skip.

- **E** — Include if data_access = 'personal' or data_access = 'anonymous'. Skip if data_access = 'none'.

- **F** — When onsite_service is true, Include F, observed outcome: applicable (reward 1). When onsite_service is false, Skip F, observed outcome: inapplicable (reward 0).
