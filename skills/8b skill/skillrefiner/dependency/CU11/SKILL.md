component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Runtime First**: Install Runtime (`runtime_ready`) before any other component. This foundational prerequisite enables all subsequent installations.
2. **Prerequisite Verification**: Before installing any component, inspect `available_outputs` to confirm all dependencies are met. Independent installations may be reordered only if prerequisites are validated.
3. **Target Output Focus**: The required_output is the direct product of a single installation tool. Submit only after installing this tool and confirming its output is in `available_outputs`.
4. **Component-Specific Guardrails**: 
   - **PDF**: Verify `layout_ready` and `text_ready` before installing `pdf_ready`.
   - **Print**: Confirm `runtime_ready` and `layout_ready` are available before installing `print_ready`.
5. **Minimal Installation**: Install only the missing components needed for the required_output. Avoid unnecessary installations that do not contribute to the target output.

### Enforcement
- Inspect `available_outputs` before each installation attempt.
- Submit only when the required_output is explicitly present in `available_outputs` after all dependencies are satisfied.