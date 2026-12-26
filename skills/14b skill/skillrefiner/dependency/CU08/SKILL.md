---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisites and Dependencies
1. **Runtime_ready** is mandatory before installing Glyph, Font, Text, Layout, Raster, Print, or Screen (CU08-R09, CU08-R13, CU08-R15, CU08-R19). Failure to install Runtime first voids the image (CU08-R02, CU08-R04).
2. **PDF installation** requires: raster_ready, layout_ready, and text_ready (CU08-R09, CU08-R16). Runtime_ready alone is insufficient (CU08-R10).
3. **Print installation** requires: raster_ready, layout_ready, and text_ready (CU08-R13, CU08-R14). Runtime_ready alone is insufficient (CU08-R14).
4. **Export installation** requires no prerequisites beyond starting_stock (CU08-R01). However, missing components in starting_stock (e.g., glyph_ready) can block installation (CU08-R02).
5. **Preview installation** requires layout_ready or raster_ready (CU08-R12). Runtime_ready alone is insufficient.
6. **Raster installation** requires: runtime_ready, glyph_ready, font_ready, text_ready, and layout_ready (CU08-R15, CU08-R20). PDF installation does not satisfy raster_ready (CU08-R16).
7. **Screen installation** requires: runtime_ready, glyph_ready, font_ready, and layout_ready (CU08-R18). Runtime_ready alone is insufficient.

## Acceptance Rules
- **Successful operations** follow the dependency chain: Runtime → Glyph → Font → Text → Layout → Raster → PDF/Print/Screen (CU08-R09, CU08-R13, CU08-R15, CU08-R19).
- **Rejected operations** occur when installing components without required prerequisites (e.g., installing PDF without raster_ready/layout_ready/text_ready) (CU08-R04, CU08-R10, CU08-R16).
- **Terminal acceptance** requires submission only after all required outputs are ready without voids. Submit_installation ends the order (CU08-R01, CU08-R03, CU08-R07, CU08-R17).

## Conflict Resolution
- **CU08-R05** (Runtime → Glyph without explicit dependency) is overridden by CU08-R09/13/15/19, which confirm Runtime is mandatory for dependent components.
- **CU08-R18** (Screen requires layout_ready) resolves ambiguity in Cluster 1 about Screen dependencies.
- **CU08-R20** (Raster requires layout_ready) invalidates assumptions that text_ready alone satisfies Raster prerequisites.
