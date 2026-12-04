---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill
## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.
```
**Core Rules:**
1. **Prerequisite Validation Mandatory** (from Cluster 101/100): Before executing any processing tool, use `inspect` to confirm all required inputs are present in available_outputs. Before submission, validate all target acceptance rules are satisfied via `inspect`.
2. **Sequential Core Dependency** (from Cluster 1): If target requires `output:activate_joint` or `output:form_core`, first execute `treat_core` → `form_core` (if needed) → `activate_joint` in sequence. Reuse existing outputs when available.
3. **Joint Assembly Priority** (from Cluster 2): For product acceptance, sequence `activate_joint` → `shape_joint` as prerequisites. Reuse `starting_stock` components (`form_core`, `treat_core`, `calibrate_bench`) without reprocessing when available. Assemble unit after joint/core preparation.
4. **Direct Execution When Possible** (from Cluster 0): If target output matches a single tool's product and prerequisites are satisfied, execute that tool directly via `finish_work_order` without intermediate steps.
5. **Submission Guardrails** (from Cluster 100): Only submit via `deliver` or `finish_work_order` after `inspect` confirms all required outputs for the target are present in available_outputs.
```