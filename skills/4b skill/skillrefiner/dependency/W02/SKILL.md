workflow-dependency
---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced rules
- Execute exactly the processing tool specified in acceptance rules for required outputs
- Submit work order immediately once required outputs are available through valid processing chains
- Follow tool dependency hierarchies to ensure prerequisite outputs are available before subsequent operations
- Process all required outputs in the exact sequence specified by acceptance rules
- Use 'finish_work_order' immediately after producing the target output

## Guardrails
- Explicitly call 'inspect' before any processing step to verify all required prerequisites are present in available_outputs
- Verify all outputs in acceptance rules for assembly/packaging steps before attempting the step
- Complete all outputs in product's acceptance rule before submission, even if not explicitly listed as prerequisites
