# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel == 'platform'.

- **D** — Include if settlement_channel == 'platform' and data_access in ['none', 'anonymous']. Skip if settlement_channel == 'direct' or data_access not in ['none', 'anonymous']. Unresolved — Conflicting evidence in case R11 (settlement_channel='platform', data_access='personal') and case R18 (settlement_channel='direct', data_access='none') where check D was included despite apparent contradictions with the derived rule.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service == true. Skip if onsite_service == false.
