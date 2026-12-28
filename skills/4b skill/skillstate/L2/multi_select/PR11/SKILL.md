# Applicable Checks

- **A** — Always include.

- **B** — Always include.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel == 'platform'.

- **D** — Include if settlement_channel == 'platform' and data_access != 'none'. Skip if settlement_channel == 'platform' and data_access == 'anonymous'. Unresolved — Conflicting evidence in PR11-008 and PR11-002 indicates uncertainty about Check D's applicability when settlement_channel is 'platform' and data_access is 'anonymous'.

- **E** — Skip if data_access is 'none'. Include if data_access is not 'none'.

- **F** — When onsite_service is true, Include check F (Onsite staff credentials) when the supplier's onsite_service is true. This is required when the supplier's staff will work on site, as evidenced by cases where onsite_service was true and the check was performed with consistent findings. When onsite_service is false, Skip check F (Onsite staff credentials) when the supplier's onsite_service is false. This is not required when staff services are off-site, as shown in cases where onsite_service was false and the check was not performed.
