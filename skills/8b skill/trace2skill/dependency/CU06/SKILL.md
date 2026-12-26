---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock explicitly before installation. Install components in this order: runtime → glyph → font → text → layout → raster → screen → preview. Confirm available_outputs expands after each successful installation. Always inspect available_outputs before installation. Use install_export, install_print, and install_preview only if their outputs are explicitly required in the target. Critical warning: Installing a component without prerequisites or an already-ready component permanently voids the image. Failed installations end the order. Begin by using 'inspect' to verify starting_stock and required_output. Analyze dependencies explicitly: install only components missing from available_outputs and strictly needed for required_output. Avoid installing components not in required_output or implied dependencies. Use 'inspect' before each installation to confirm prerequisites and available_outputs. Before installing any component: 1. Verify the target output requires this component 2. Check available_outputs and episode_completed_operations for prerequisites 3. Only install components essential to the required_output. After each installation: - Use inspect to confirm success - Validate available_outputs contains required outputs (e.g., text_ready) - Avoid non-essential components without confirming their necessity. Never submit until: * All requested outputs are achievable via inspection * Prerequisites for final output are confirmed * No irrelevant components are installed. Submit only when pdf_ready is confirmed and all requested outputs are present in available_outputs.


## New Section

## Workflow steps
1. Use `inspect` to verify starting_stock and available_outputs
2. Install components in dependency order: runtime, glyph, font, text, layout, raster, screen, preview
3. Track work units: installation attempts consume units only when available
4. Submit only when all requested outputs (e.g., raster_ready, screen_ready) are explicitly confirmed through completed installation steps