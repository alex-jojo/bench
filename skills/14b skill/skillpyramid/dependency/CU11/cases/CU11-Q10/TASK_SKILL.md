# Preview Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with dependency validation for workstation delivery requiring preview_ready

## Possible Strategies
Verify existing outputs match starting_stock, install only the missing Preview component, and submit when ready. Leverage dependency-aware installation patterns to avoid image voiding.

## Retrieved Lessons
- **Component-installation-with-dependency-chain-validation**: Provides pattern for validating prerequisites before installation
- **Dependency-cu11-cu11-r17**: Screen Installation Sequence shows how to handle workstation delivery requirements
- **Dependency-cu11-cu11-r06**: Glyph Installation Prerequisites demonstrates checking existing outputs against starting_stock

## Execution Checklist
1. Confirm starting_stock matches available outputs (export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready)
2. Check if preview_ready is already present in available_outputs
3. If missing, install_preview (no prerequisites explicitly listed in tool definitions)
4. Submit when preview_ready is confirmed in available_outputs

## Cautions
- Must avoid installing redundant components already present in starting_stock
- Ensure no hidden dependencies for Preview (tool definitions do not specify prerequisites)
- Minimize calls by skipping unnecessary inspections (starting_stock confirms required components are present)
- Submit immediately once preview_ready is achieved to avoid wasting work units

Current observations and environment feedback always override this skill.