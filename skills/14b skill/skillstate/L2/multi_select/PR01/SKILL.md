# Applicable Checks

- **A** — Include A, applicable (reward 1).

- **B** — Include B: Account ownership. The check applies to every application, regardless of the supplier's profile attributes. This is supported by all 18 pre-action states (S1-S18) where inspect(B) was performed with a reward of 1, indicating applicability in every case. Case outcomes show B was consistently included in reports, even when findings were negative (e.g., account_owner_mismatch in R05). No state or case outcome indicates B was ever inapplicable or optional.

- **C** — When settlement_channel == 'direct', Include C: Direct settlement documents. When settlement_channel != 'direct', Skip C: Direct settlement documents.

- **D** — When settlement_channel == 'platform', Include D Platform payment authorization. When settlement_channel != 'platform', Skip D Platform payment authorization.

- **E** — Include if data_access == 'personal'. Skip if data_access != 'personal'.

- **F** — When onsite_service is true, Include F: Onsite staff credentials. When onsite_service is false, Skip F: Onsite staff credentials.
