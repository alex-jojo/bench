---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify prerequisites using `inspect` before applying any tool. Confirm the supplier's batch status to avoid reapplying single-use operations. Follow the sequence: load_dictionary → index_accounts → map_lines → aggregate → publish. Verify available_outputs after each step to confirm progress toward the required deliverable.

Expand store first, then account, then period groups to ensure metadata availability. Only perform necessary expansions to meet delivery requirements. When dictionary_attached is required, directly use load_dictionary without expansions or mappings. Skip expand_account, expand_period, and expand_store unless explicitly required by the target output.

Leverage pre-existing outputs from starting_stock. Always validate the presence of required outputs (e.g., dictionary_attached) before proceeding. Publish immediately when store_totals matches the target output and no missing prerequisites exist.
