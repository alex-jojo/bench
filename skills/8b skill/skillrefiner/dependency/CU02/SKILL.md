component-upgrade

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Dependency Chain Validation**: Install components in the sequence runtime → glyph → font → text → layout → [final_output], but only after explicitly verifying all prerequisites via `inspect` are met.
2. **Direct Output Installation**: If the required_output is achieved by a single component (e.g., install_print → print_ready), install it directly after confirming its prerequisites are satisfied.
3. **Prerequisite Guardrails**: Before installing any component with dependencies, use `inspect` to confirm all required outputs (e.g., layout_ready/text_ready for pdf_ready) are present in available_outputs.
4. **Critical Foundation**: Runtime_ready must be installed first, with glyph_ready installed within 2 steps of runtime_ready completion to avoid voidance.

### Failure Prevention
- Never install components without verifying prerequisites via `inspect`.
- Avoid skipping components in the dependency chain unless explicitly confirmed to be unnecessary by `inspect`.
- Submit only when all requested outputs are explicitly confirmed in available_outputs.