---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Prerequisite Validation Mandatory** (Guardrail from negative clusters): Before applying any operation, explicitly verify all required inputs are present in available_outputs. For example, 'expand_store' requires 'mapped_rows', 'load_dictionary' requires 'account_index', and 'map_lines' requires 'dictionary_attached'.

2. **Direct Expansion for Deliverables** (Cluster 0): When the deliverable requires a specific group expansion (account, store, or period), apply the corresponding expand_* tool directly. This produces the required output in available_outputs, making it sufficient for publication **only after confirming no additional prerequisites are needed**.

3. **Dictionary-First Mapping Workflow** (Cluster 1): When mapped_rows is required, first execute load_dictionary (if not already present), then expand_period and/or expand_store to access source_rows, followed by map_lines. Skip expansions if required data is already in starting_stock, but **only after confirming dictionary_attached is present**.

4. **Explicit Period Expansion Check** (Cluster 103): If period_expanded is explicitly required, verify its availability after account/store expansions. Execute expand_period explicitly if the output is missing and the deliverable specifies period_expanded.

5. **Pre-Publication Prerequisite Inspection** (Cluster 101): Before publishing, inspect all deliverable prerequisites (including dictionary_attachment, processing dependencies, and required_output) to ensure completeness. Do not assume 'source_rows' or 'required_output' alone suffice.

**Conflict Resolution:** Positive behaviors are conditional on prerequisite validation. No step should be applied without first checking available_outputs and operation history.