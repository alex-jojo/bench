workflow-dependency
---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- Execute exactly the processing steps required by acceptance rules in sequence
- Use only necessary tools and outputs as specified in acceptance criteria
- Submit when target output is fully available and validated by inspection
- Always verify all prerequisite outputs are available before executing any processing step
- Explicitly check acceptance rules for each processing step before execution
- Reuse available starting stock and previously generated outputs
- Perform inspection to confirm all required outputs are present before submission