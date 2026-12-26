---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

---

## Reinforced Rules

- Use expand_account when the deliverable requires account_expanded, but only after inspecting available_outputs to verify group exposure status
- Use expand_period when the deliverable requires period_expanded, but only after inspecting available_outputs to verify group exposure status
- Use expand_store when the deliverable requires store_expanded, but only after inspecting available_outputs to verify group exposure status
- Publish only after the required expansion output is available
- Apply 'load_dictionary' before any mapping or aggregation steps that require account dictionary data, but only when 'dictionary_attached' is not already present in available_outputs
- Sequence tool applications to ensure required outputs (e.g., dictionary_attached, account_index) are present before publication
- Avoid unnecessary expansions (account/period/store) when alternative paths (e.g., direct mapping/aggregation) suffice

## Guardrails

- Do not attempt expansion tools (expand_period, expand_store) without verifying group exposure status via inspection
- Do not use index_accounts immediately after expand_account without confirming prerequisite conditions
- Do not publish before achieving all required outputs (e.g., store_expanded) through correct tool sequences
- Do not attempt to apply tools with unmet prerequisites, as this causes irreversible candidate voids
