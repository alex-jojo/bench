---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Rules:**
1. To generate a deliverable requiring [X]_expanded, first execute the corresponding expand_[X] tool, as no other operation produces this output.
2. Before performing map_lines or aggregate, ensure dictionary_attached is present by executing load_dictionary if needed.

**Guardrails:**
- Load_dictionary must be executed before any operation that depends on dictionary_attached, ensuring the account dictionary is attached before mapping, expansion, or publication steps are attempted.
- Before applying any processing operation, inspect available_outputs to confirm all required prerequisites are satisfied and no redundant operations are being applied.
- Before applying any tool, verify all required inputs are present in available_outputs. If not, generate missing prerequisites through expansion/indexing tools first.