# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct' or settlement_channel == 'platform'. Skip if settlement_channel != 'direct' and settlement_channel != 'platform'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'. Unresolved — Case R03 (settlement_channel='platform', data_access='personal') shows D is not included despite the L1 skill suggesting it should be required. This conflict requires further analysis of the training evidence.

- **E** — When data_access is 'personal' or 'anonymous' and supplier_tier is 'premium' or 'standard', Include E (Data processing terms) when data_access is 'personal' or 'anonymous' and supplier_tier is 'premium' or 'standard'. This aligns with 13 out of 15 cases where E was required, including scenarios with 'personal' data_access and 'premium' tier. The skill's condition remains valid: E applies iff data_access is 'personal' or 'anonymous' and supplier_tier is 'premium' or 'standard'. When data_access is 'none' and access controls are missing, Skip E (Data processing terms) when data_access is 'none' and access controls are missing. This is supported by the first bucket where data_access='none' and reward=0, indicating E is not required in this case.

- **F** — Include if onsite_service is true. Skip if onsite_service is false.
