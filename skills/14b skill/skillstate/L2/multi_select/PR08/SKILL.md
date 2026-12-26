# Applicable Checks

- **A** — Always include.

- **B** — Include B: Account ownership, finding: consistent or account_owner_mismatch. When never, Skip B: Account ownership.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'.

- **D** — When settlement_channel == 'platform', Include D, observed effect: check applies (reward 1). When settlement_channel != 'platform', Skip D, observed effect: check does not apply (reward 0).

- **E** — When data_access is 'none' and supplier_tier is 'standard', Skip E, observed inapplicable (reward 0) in PR08-003. When data_access is not 'none' or supplier_tier is not 'standard', Include E, observed applicable (reward 1) in PR08-009.

- **F** — Include if onsite_service is true and supplier_tier is premium. Skip if onsite_service is false or supplier_tier is not premium.
