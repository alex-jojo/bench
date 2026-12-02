## Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
1. Install only the component whose 'produces' field matches the required_output
2. Follow the validated installation sequence for required outputs
3. Verify all prerequisites are present in available_outputs before installation
4. Inspect available_outputs explicitly to confirm dependency satisfaction
5. Submit only when the required_output is explicitly produced by an installation
6. Install components in the exact order validated in successful traces
7. Avoid installing non-required components without explicit dependency validation