# Applicable Checks

- **A** — Include A, finding: consistent or subject_identity_mismatch, evidence_id: V1-V5 depending on case. Skip if never.

- **B** — Always include.

- **C** — When settlement_channel == 'direct', Include check C. The check applies when the settlement_channel is 'direct', as supported by buckets PR06-001 and PR06-007, which show that inspections returned reward 1 for applications with settlement_channel:direct. This aligns with case outcomes where check C was included in applications with direct settlement channels. When settlement_channel != 'direct', Skip check C. There is no evidence in the training data that check C is required when settlement_channel is not 'direct'. Buckets and case outcomes only show check C being applicable when the settlement_channel is 'direct'.

- **D** — When settlement_channel == 'platform', Include D: Platform payment authorization. When settlement_channel != 'platform', Skip D: Platform payment authorization.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — Include if onsite_service is true. Skip if onsite_service is false. Unresolved — The PR06-004 bucket indicates potential exceptions when onsite_service is true, but no specific attributes (e.g., supplier_tier, data_access) are identified as influencing applicability. Further validation is needed to confirm if these exceptions are valid or artifacts of incomplete data.
