workflow-dependency
---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Execute tools in the sequence dictated by acceptance rules and processing dependencies
- Reuse available outputs from starting_stock or previous steps to minimize calls
- Submit via finish_work_order or deliver when the target output is confirmed available
- Always call 'inspect' before attempting any processing step with defined prerequisites
- Complete calibrate_bench before executing tune_unit
- Check available_outputs first for required target outputs
- Execute minimal processing steps required by acceptance rules
- Complete assemble_unit and package_unit as final steps before delivery
- Verify available_outputs and completed operations via inspect before proceeding

## Guardrails
- Do not assume prerequisite outputs are available; explicitly confirm via inspect
- Do not execute tune_unit without output:calibrate_bench
- Do not proceed with processing steps that have missing prerequisites