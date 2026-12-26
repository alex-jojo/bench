---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- **Install_export** requires runtime_ready, glyph_ready, font_ready, layout_ready, and pdf_ready to be available (CU12-R01). Install_export must be the final action before submission.
- **Install_font** requires runtime_ready and glyph_ready (CU12-R03). Install_font must complete before install_text (CU12-R19).
- **Install_text** requires runtime_ready, glyph_ready, and font_ready (CU12-R19).
- **Install_preview** requires export_ready or an unstated component (CU12-R12/R16). Preview must be the final action before submission.
- **Install_print** requires runtime_ready, glyph_ready, font_ready, text_ready, and pdf_ready (CU12-R06/R14). Print must be the final action before submission.
- **Install_raster** requires runtime_ready, glyph_ready, font_ready, text_ready, and layout_ready (CU12-R16). Raster must be the final action before submission.
- **Install_screen** requires runtime_ready, font_ready, glyph_ready, text_ready, and layout_ready (CU12-R20). Screen must be the final action before submission.
- **Install_layout** has no strict prerequisites (CU12-R05). Can be installed at any time before required_output.
- **Install_pdf** requires runtime_ready, glyph_ready, font_ready, layout_ready, and text_ready (CU12-R04/R10). PDF must be installed before export (CU12-R01).
- **Install_glyph** requires runtime_ready (CU12-R05). Glyph must be installed before font (CU12-R03).
- **Install_runtime** has no prerequisites (CU12-R05). Must be installed before glyph (CU12-R03) or layout (CU12-R07).
- **Submission** succeeds only when the required_output is the last installed component (CU12-R01/R11/R13/R15/R17). All components must be available in available_outputs before submission.

## Prerequisites
- Check available_outputs before installing any component. Install only if all prerequisites are met.
- Required_output must be the final installed component. Non-critical components can be installed in any order before it.
- Failed installations (e.g., missing_processing_prerequisite) invalidate the image, ending the order. Retry with correct dependencies.

## Exceptions
- Preview may require unstated dependencies (CU12-R12/R16). Install export_ready before preview if possible.
- Print may require unstated dependencies (CU12-R06/R14). Install pdf_ready and export_ready before print.

## Acceptance
- Terminal acceptance occurs after submitting with required_output as the final installed component. All other components must be available but are not strictly required for submission (CU12-R02/R04/R06/R08/R10/R12/R14/R16/R18/R20).

## Actions
1. Use `inspect` to verify available_outputs and remaining resources.
2. Install components in dependency order, ensuring prerequisites are met.
3. Submit only when required_output is the last installed component and all outputs are available.

