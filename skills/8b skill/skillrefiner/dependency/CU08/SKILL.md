component-upgrade

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
# Component upgrade skill

## Reinforced rules
1. Install components in prerequisite-respecting sequences to avoid voiding the image
2. Prioritize installing Runtime (install_runtime) before dependent elements like Glyph, Font, Text, Preview, Print, Export, and PDF
3. Validate all prerequisite components (e.g., layout_ready for Export/Print, runtime_ready for dependent components) are available before installation
4. Only install components necessary for the required_output, avoiding unnecessary steps
5. Use inspect tool to verify component availability and dependency chains before installation

## Guardrails
- Never install components without confirming their prerequisites are met
- Always check for implicit dependencies (e.g., layout_ready for Export/Print) before installation
- Submit only when all requested outputs are explicitly confirmed in available_outputs

```