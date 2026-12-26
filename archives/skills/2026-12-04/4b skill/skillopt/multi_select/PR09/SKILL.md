

For each check, determine applicability based on the five attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) and inspect all applicable checks.

Use 'request_changes' if any applicable check has a defective finding; otherwise, use 'approve' for the decision.

Inspect each check independently, even if a defect is found, and include every inspected check in the report with its finding and evidence ID.

Check B (Account ownership) and F (Onsite staff credentials) only apply when onsite_service is 'true'
