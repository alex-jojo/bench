# Plan a Locked Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `print_ready` on a supplier-locked work image and submit it using the fewest calls supported by the known state.

## Possible Strategies
Work backward from `required_output`. If every requested output is already ready, submit without installing anything. Otherwise, compare the current ready set with the verified Runtime → Glyph → Raster → Print route. Reuse supplied and confirmed outputs, and follow the verified order for any missing steps whose readiness conditions are established.

## Retrieved Lessons
`dependency-cu01-cu01-r13` verified that Print installed with only `runtime_ready`, `glyph_ready`, and `raster_ready` available, and that the Print submission was accepted. From empty stock, Runtime installed first, Glyph installed with Runtime ready, and Raster installed with Runtime and Glyph ready. These are sufficient states for the recorded steps, not proof that every earlier output is a direct or necessary prerequisite.

`dependency-cu01-cu01-r02` and `dependency-cu01-cu01-r15` reinforce planning from supplied stock and successful receipts rather than replaying previous installations or inspecting by default. The Screen, Layout, and Text routes do not establish any additional Print prerequisites.

## Execution Checklist
1. Read `required_output`, `starting_stock`, the latest confirmed outputs, and the remaining work units and calls. Stock counts as ready even if it is absent from `episode_completed_operations`, which records only successful operations during this order.
2. Before each proposed installation, skip it if its output is already ready. Otherwise, verify that the ready set meets the established prerequisite conditions. Reserve one work unit per planned installation and one call per installation, plus one call for submission.
3. For CU01-Q04, `print_ready` is the only requested output. Runtime, Glyph, and Raster are already supplied, so call `install_print` directly. The stated 11 work units and 13 calls cover the plan; no inspection or other installation is needed.
4. Confirm `print_ready` from the successful installation receipt or the updated `available_outputs`. Once every requested output is confirmed ready, call `submit_installation` and check the submission receipt for acceptance. For CU01-Q04, one Print installation and one submission are the minimum: **two calls and one work unit**.
5. Use `inspect` only if uncertainty about readiness or resources changes the next decision. It costs one call and no work units; it reports state, not undocumented prerequisite rules.

## Cautions
A duplicate installation or an attempt with a missing prerequisite permanently voids the only image. Never use an installation to test a guess. Tool descriptions identify outputs, not prerequisites. Every attempted action costs a call, and an installation without a work unit has no effect. An `invalid_action_format` receipt means no action executed: do not mark the output ready. Submission is terminal, so never use it to check whether an incomplete image qualifies.

Current observations and environment feedback always override this skill.