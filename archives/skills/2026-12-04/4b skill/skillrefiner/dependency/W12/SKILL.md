name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforcement Rules
- Always inspect available_outputs first to identify required processing steps in acceptance rules, then apply them in sequence until target output is achieved.
- Use the specific tool that directly generates the target output when available
- Prioritize reuse of starting_stock items when they satisfy acceptance rules
- Include all required outputs (assemble_unit, package_unit, tune_unit, calibrate_bench, etc.) in any valid processing sequence
- When the target output is directly producible by a single tool with no prerequisites, execute that tool immediately after inspecting available_outputs

## Guardrails
- Explicitly call 'inspect' before any processing step that depends on previously generated outputs
- Verify all outputs in the product's acceptance rule are present before attempting delivery or submission
- Check starting_stock against acceptance rules first: if an output is available in starting_stock and required by acceptance rules, use it instead of processing
- Ensure calibrate_bench is included in the sequence

## Softening Rules
- Assuming tool execution is possible as long as inputs are present without verifying full prerequisite satisfaction
- Overlooking that tool execution may require preconditions not explicitly stated in tool descriptions
- Assuming that completing core processing steps automatically satisfies product acceptance criteria
- Overlooking the necessity of executing packaging and tuning steps when acceptance rules explicitly require them