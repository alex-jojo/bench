---
name: standardized-sequential-component-installation
description: |
  A high-level abstract skill defining the standardized process of installing components in dependency order to achieve targeted outputs.
---

# Standardized Sequential Component Installation

## Purpose  
Define a reusable pattern for installing components in a required order to satisfy target output dependencies through standardized sequential workflows.

## When to Use  
When a work order requires installing components in a specific dependency chain to achieve a required output, ensuring prerequisites are met in exact order.

## Inputs / Expected Context  
- Target output (e.g., export_ready, font_ready, pdf_ready)  
- Component sequence (e.g., runtime → glyph → font → layout → pdf → export)  
- Available outputs from the current image  

## Workflow  
1. Delegate to a standardized sequential installation process (e.g., `sequential-component-installation`)  
2. Install components in the specified order, verifying each step  
3. Confirm the final component in the sequence is ready  
4. Submit the work order when the target output is confirmed in `available_outputs`  

## Verification  
- Components must be installed in the exact order specified  
- The final component in the sequence must be ready  
- The target output must be present in `available_outputs`  
- No missing prerequisites in the sequence  

## Constraints / Guardrails  
- Missing any component in the sequence voids the image  
- Components must follow the exact dependency order  
- Install only missing components needed for the target output  
- Submit only when all required outputs are ready  
- Validate prerequisites before attempting installation  

## Output  
A standardized installation process that ensures target outputs are achieved through ordered component installation, with no voided work orders due to unmet dependencies.
