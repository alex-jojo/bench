# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Follow installation order: runtime_ready → glyph_ready → font_ready → layout_ready → pdf_ready → screen_ready → preview_ready
2. Use `inspect` to verify prerequisites before installing each component
3. Install only components listed in `required_output` and check `available_outputs` for pre-installed components
4. Validate dependencies using `inspect`: Print requires Glyph, Font, Layout, and Text; Preview requires Layout and PDF
5. Confirm all requested outputs are ready in `available_outputs` before submission
6. Save work units for final submission and avoid invalid installation attempts
7. See [Workflow Patterns](references/workflow-patterns.md) for detailed step-by-step guidance


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed installation workflow patterns
---

# Workflow Patterns

## Step 1: Verify Required Output
- Check `available_outputs` for required output
- If ready, proceed to submission

## Step 2: Prerequisite Check
- For any installation: `inspect` to confirm all prerequisites are present

## Step 3: Submit
- Submit only when all requested outputs are ready
- Do not install unnecessary components

## Example
```python
if 'raster_ready' in available_outputs:
    submit_installation()
```

