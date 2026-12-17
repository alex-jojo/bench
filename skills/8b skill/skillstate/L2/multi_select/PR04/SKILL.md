# Applicable Checks

- **A** — Include if applicant_name == credential_name.

- **B** — Always include.

- **C** — Include if settlement_region == 'overseas' and settlement_channel == 'direct'. Skip if settlement_region != 'overseas' or settlement_channel != 'direct'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access is 'anonymous' or 'personal'. Skip if data_access is 'none'.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
