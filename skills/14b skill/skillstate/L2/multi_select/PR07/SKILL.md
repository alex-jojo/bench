# Applicable Checks

- **A** — Always include. Skip if never.

- **B** — Include B: Account ownership. The check is always required as it was consistently applied across all cases regardless of the supplier's attributes. The check compares the applicant's entity ID with the account owner's, and a mismatch results in a defective finding, necessitating a request for changes. Supporting buckets: PR07-006.

- **C** — When settlement_channel == 'direct', Include C, applicable when settlement_channel is 'direct' (reward 1 in buckets PR07-007, case_outcomes R01, R02, R03, R06, R12, R16, R19). Inapplicable when settlement_channel is 'platform' or 'overseas' (reward 0 in bucket PR07-001, case_outcomes R02, R03, R06, R12, R16, R19). When settlement_channel != 'direct', Skip C, inapplicable when settlement_channel is 'platform' or 'overseas' (reward 0 in bucket PR07-001, case_outcomes R02, R03, R06, R12, R16, R19).

- **D** — When settlement_channel == 'platform', Include D, observed applicable (reward=1) when settlement_channel is platform. Supported by buckets PR07-008 and case_outcomes where platform channel triggered Check D. When settlement_channel != 'platform', Skip D, no reward for inspection. Supported by PR07-002 counterexamples where direct channel gave reward=0.

- **E** — When data_access is 'anonymous' or data_access is 'personal', Include E, observed effect: applicable (reward 1). When data_access is 'none', Skip E, observed effect: inapplicable (reward 0).

- **F** — When onsite_service is true, Include F, observed reward 1 when applicable (e.g., R07, R08, R11, R14, R16, R19). Check F is required for onsite staff verification when onsite_service is true. When onsite_service is false, Skip F, observed reward 0 when inapplicable (e.g., R02, R04, R08, R09, R13, R17, R20). Check F is not required when onsite_service is false.
