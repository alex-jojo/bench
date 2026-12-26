# Plan a Locked Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver and submit a single-use work image with `print_ready`, without reinstalling ready components or adding unrelated ones.

## Possible Strategies
Use the verified Runtime → Glyph → Raster → Print route as a baseline. Remove steps whose outputs are already ready, preserve the order of the remaining steps, and reserve one call for submission. If all requested outputs are already ready, submit without installing anything.

## Retrieved Lessons
- `dependency-cu01-cu01-r13` records an accepted Print submission after Runtime, Glyph, Raster, and Print were installed in that order, with no other components present. This establishes a sufficient route, not a complete prerequisite graph.
- `dependency-cu01-cu01-r02` confirms that Raster installed with Runtime and Glyph ready, including when Runtime came from supplied stock. Track readiness from stock and confirmed receipts rather than replaying an empty-image route.
- `dependency-cu01-cu01-r17` and `dependency-cu01-cu01-r08` reinforce skipping ready outputs and submitting as soon as the requested outputs are confirmed, rather than continuing into unrelated installations.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and the remaining budgets. Count supplied outputs as ready before the first action. Use `inspect` only if it can resolve uncertainty about current outputs or resources; it costs one call and no work units. Its `episode_completed_operations` records successful operations in this order, not supplier installations.
2. For a Print-only order with `runtime_ready` and `glyph_ready` supplied and no other outputs ready, the shortest supported plan uses two work units and three calls, including submission. The stated 11 work units and 13 calls are sufficient. Do not reinstall Runtime or Glyph.
3. Call `install_raster` only if `raster_ready` is missing, Runtime and Glyph are confirmed ready, and a work unit is available. Confirm `raster_ready` from the successful receipt before proceeding.
4. Call `install_print` only if `print_ready` is missing, Runtime, Glyph, and Raster are confirmed ready, and a work unit is available. Confirm `print_ready` from the successful receipt.
5. Once every requested output is confirmed ready, call `submit_installation` and check for acceptance. The verified Print run returned `publication_accepted`. No additional inspection is needed if the receipts establish readiness.

## Cautions
Tool descriptions name produced outputs, not prerequisites. The known route does not prove that every earlier output is a direct prerequisite or that a shorter route is impossible. Do not test an unverified shortcut on the only image: a duplicate or premature installation permanently voids it. An `invalid_action_format` receipt means no action executed, and an installation attempt with no work units has no effect. In either case, do not add the expected output to the ready set.

Current observations and environment feedback always override this skill.