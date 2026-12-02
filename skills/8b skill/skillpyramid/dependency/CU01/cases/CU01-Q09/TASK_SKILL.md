# Workstation Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the missing `preview_ready` and `print_ready` components while reusing existing `export_ready` from starting_stock, then submit the completed workstation.

## Possible Strategies
1. Confirm `export_ready` is already available from starting_stock.
2. Install `preview_ready` using `install_preview` (no prerequisites identified).
3. Install `print_ready` using `install_print` (requires `runtime_ready` already in starting_stock).
4. Submit the installation once all required outputs are confirmed.

## Retrieved Lessons
- **runtime-installation**: Confirm `runtime_ready` is available (already in starting_stock) before dependent installations.
- **dependency-cu01-cu01-r14**: `print_ready` requires `runtime_ready` (already satisfied).
- **dependency-cu01-cu01-r02**: `export_ready` requires `layout_ready` and `text_ready` (already in starting_stock, so no action needed).

## Execution Checklist
1. **Inspect** the current state to confirm `export_ready` is available and `runtime_ready` is present (no cost).
2. **Install preview** using `install_preview` (costs 1 work unit).
3. **Install print** using `install_print` (costs 1 work unit).
4. **Submit** the installation via `submit_installation` once all required outputs are confirmed.

## Cautions
- Do not install `export_ready` as it is already in starting_stock.
- Ensure `runtime_ready` is confirmed before installing `print_ready` (already satisfied).
- Monitor work_units: this workflow consumes 2 units (installation steps) and 1 unit for submission (total 3 units).
- Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.