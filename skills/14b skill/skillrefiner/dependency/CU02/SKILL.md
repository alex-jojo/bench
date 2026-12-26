---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisites and Installation Rules

### Core Dependencies
1. **Runtime** must be installed first in all successful cases (CU02-R01, CU02-R09, CU02-R19). No other component can be installed without it.
2. **Glyph, Font, Text** must be installed in any order after Runtime, but all must be complete before installing **Layout** (CU02-R07, CU02-R11, CU02-R17).
3. **Layout** is required for **PDF** (CU02-R04, CU02-R10) and **Preview** (CU02-R08, CU02-R12). **Layout** must precede **Screen**, which must precede **Preview** (CU02-R11, CU02-R17).
4. **Raster** is required for **Print** (CU02-R13, CU02-R16) and **Preview** (CU02-R08, CU02-R12). **Print** requires **Runtime**, **Glyph**, and **Raster** (CU02-R13).
5. **Export** requires **Layout** and **Raster** (CU02-R02, CU02-R04, CU02-R10). However, in CU02-R01, Export succeeded without Raster, suggesting Raster may be optional if already present in starting_stock. This remains unresolved due to conflicting evidence.

### Terminal Failures
- Installing **Export** without **Layout** (CU02-R02, CU02-R04, CU02-R10) or **Print** without **Raster** (CU02-R14, CU02-R16) voids the image.
- Installing **Screen** without **Layout** (CU02-R18, CU02-R20) or **Preview** without **Layout** or **Raster** (CU02-R08, CU02-R12) voids the image.

### Starting Stock
- Only **runtime_ready** is guaranteed in starting_stock unless explicitly stated in the work order.

### Acceptance Requirements
- Submit only when all required outputs are ready and no prerequisites are missing.
- Avoid installing components with unmet prerequisites (e.g., **Screen** without **Layout**).

### Conflicts and Uncertainties
- **Export**'s dependency on **Raster** is unresolved (CU02-R01 vs. CU02-R02).
- **Preview** may require **Layout** or **Raster** (CU02-R08, CU02-R12).