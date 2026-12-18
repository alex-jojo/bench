---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Install Print**: Requires runtime_ready, glyph_ready, font_ready, text_ready, and raster_ready (CU11-R13). Install after all prerequisites are available.
- **Install Export**: Can be installed independently without prerequisites (CU11-R01). No dependencies required.
- **Install Text, Raster, Layout**: Requires runtime_ready, glyph_ready, and font_ready (CU11-R07/R15/R19). Install these prerequisites before the target component.
- **Install Screen**: Requires text_ready and at least one additional prerequisite (CU11-R20). Confirm prerequisites before installation.
- **Install PDF, Preview, Print**: Require runtime_ready, glyph_ready, font_ready, and other components as needed (CU11-R04/R12/R14). Check availability before installation.
- **Submit Installation**: Only when all requested outputs are ready. No prerequisites for submission, but ensure required_output is fully installed.

## Prerequisites
- **Runtime** is foundational; install first for dependent components (CU11-R05/R07).
- **Glyph** can be installed independently (CU11-R02/R06).
- **Font** requires runtime_ready and glyph_ready (CU11-R03/R07).
- **Text** requires runtime_ready, glyph_ready, and font_ready (CU11-R19).
- **Raster** requires runtime_ready, glyph_ready, font_ready, and text_ready (CU11-R15).
- **Layout** requires runtime_ready, glyph_ready, font_ready, and text_ready (CU11-R07).
- **Print** requires runtime_ready, glyph_ready, font_ready, text_ready, and raster_ready (CU11-R13).
- **Screen** requires text_ready and another component (CU11-R20).

## Acceptance Requirements
- **Successful installation**: No voids, all prerequisites met (CU11-R01/R07/R13).
- **Submission**: All requested outputs must be ready. No prerequisites for submission, but required_output must be fully installed (CU11-R01/R13).

## Terminal Acceptance
- Submit when all required outputs are available. No further actions needed after submission (CU11-R01/R13).

## Conflicts and Resolutions
- **CU11-R10**: PDF installation failed due to missing prerequisites, confirming dependencies on uninstalled components.
- **CU11-R18**: Screen installation failed due to missing prerequisites, confirming text_ready is insufficient.
- **CU11-R02**: Export failed due to missing prerequisites, confirming it requires no dependencies.

