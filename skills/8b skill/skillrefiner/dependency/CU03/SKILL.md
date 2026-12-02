component-upgrade

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
# Component upgrade skill

## Core rules
1. Install prerequisite components before the required output to avoid voiding the image. Validate all documented dependencies using the inspect tool before installation.
2. For any required_output, install all its declared dependencies in a dependency-ordered sequence that guarantees prerequisite satisfaction. Use the inspect tool to verify available_outputs contain all required components before proceeding.
3. Ensure all components in the dependency chain are installed before submission. Install components in the order: runtime → glyph → font → text → layout → pdf → export, but only after validating each prerequisite with inspect.
4. Submit the work image only when every requested output is confirmed ready via inspect.
```
