# Applicable Checks

- **A** — Always include.

- **B** — Include B: Account ownership. The check is required for all applications regardless of settlement_region, settlement_channel, data_access, onsite_service, or supplier_tier. All 19 pre_action_states (S1-S19) show applicability with reward=1 in the first inspection. When never, Skip B: Account ownership. No evidence supports this condition.

- **C** — Include if settlement_channel == 'direct'. Skip if settlement_channel != 'direct'.

- **D** — Include if settlement_channel == 'platform'. Skip if settlement_channel != 'platform'.

- **E** — Include if data_access != 'none'. Skip if data_access == 'none'.

- **F** — When onsite_service is true and supplier_tier is premium, Include F, observed effect: applicable (reward 1). When onsite_service is false or supplier_tier is not premium, Skip F, observed effect: inapplicable (reward 0).
