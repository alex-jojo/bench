component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

```
Reinforce:
- Install components in dependency-ordered sequences to avoid irreversible failures
- Prioritize installing required output last after all dependencies are in place
- Incrementally add components to available_outputs without omitting necessary prerequisites

Reinforce:
- Install only components strictly required for the target output
- Avoid installing components that are not prerequisites for the required output
- Validate that required outputs can be achieved directly when possible

Guardrails:
- Verify all prerequisite components (print_ready, layout_ready, font_ready, pdf_ready) before attempting export_installation
- Check PDF-specific prerequisites (layout_ready, text_ready) before install_pdf
- Check prerequisite components (layout_ready, pdf_ready, text_ready) before installing Preview/Screen

Suggested edit: Add rule: "Install required output components last in the sequence after all their dependencies are installed and available. Verify all prerequisite components for critical outputs (export, PDF, Preview, Screen) before installation attempts."
```
