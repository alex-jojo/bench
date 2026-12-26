component-upgrade

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Core Rules
1. **Dependency Chain Enforcement**: Install components in prerequisite order: Runtime → Glyph → Font → Text → Layout → PDF → Export/Raster/Print, ensuring each step's output is available before proceeding to dependent components.
2. **Triple-Check Guardrails**: Before installing Export/Print/Layout, explicitly verify availability of Text, Layout, and PDF via an 'inspect' step.
3. **Sequential Validation**: Install Runtime, Glyph, and Screen components before installing Preview/Screen. Validate all prerequisites via 'inspect' before any installation attempt.
4. **Critical Inspection**: Perform an 'inspect' operation before installing any component to confirm all declared prerequisites are present in available_outputs.
5. **Failure Prevention**: Avoid installing PDF without first ensuring layout_ready and text_ready are available.