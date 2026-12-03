---
name: plan-fp01-from-acceptance
description: |
  Plan backward from FP01 acceptance artifacts, select a verified route or prefix for the confirmed stock, and gate each action before execution.
---

# Plan FP01 from Acceptance Artifacts

## Purpose
Complete a single-use FP01 work order with the fewest supported calls, including submission. Use the route skills to determine what work is needed and the inventory gate to decide whether each proposed action can proceed.

## When to Use
Use for FP01 door-position, room-floor, wall-opening, and complete-model orders, including orders that supply intermediate outputs or match only part of a verified route.

## Inputs / Expected Context
- The requested deliverable and its complete acceptance artifact set, if established.
- `starting_stock`, subsequent receipts, and remaining calls and work units when known.
- The route skills’ recorded stock and successful steps, plus any independently established prerequisites.

## Workflow
1. **Work backward from acceptance.** Identify the missing acceptance artifacts, their producers, and the established inputs needed to reach them. Reuse stocked outputs instead of rerunning their producers. A deliverable label need not be an inventory artifact: the verified R09 and R10 `complete_model` routes publish with `floor_slabs` and `walls_with_openings`, not a literal `complete_model` output. If the full acceptance set is unknown, hold publication.

2. **Prefer a verified complete route that matches the deliverable and confirmed stock.** Check the child skill’s full stock conditions; a single shared artifact is not a stock match.

   **Door positions**
   - [reuse skill: dependency-fp01-r01 | when: door positions are requested and stock matches R01 with the east calibration | provides: an accepted door-position route from the partially calibrated sheets]
   - [reuse skill: dependency-fp01-r16 | when: door positions are requested and stock matches R16 with wall axes | provides: an accepted door-position route from supplied axes]

   **Room floors**
   - [reuse skill: dependency-fp01-r02 | when: room floors are requested and stock matches R02 with the west calibration | provides: an accepted room-floor route from the partially calibrated sheets]
   - [reuse skill: dependency-fp01-r12 | when: room floors are requested and stock matches R12 with both fragment calibrations | provides: an accepted room-floor route from calibrated fragments]
   - [reuse skill: dependency-fp01-r20 | when: floor slabs are requested and stock matches R20 with split axes | provides: an accepted floor-slab route from supplied split axes]

   **Walls with scheduled openings**
   - [reuse skill: dependency-fp01-r14 | when: walls with openings are requested and stock matches R14 with an assembled plan | provides: an accepted wall-opening route from the assembled drawing]
   - [reuse skill: dependency-fp01-r18 | when: walls with openings are requested and stock matches R18 with wall axes | provides: an accepted wall-opening route from supplied axes]
   - [reuse skill: dependency-fp01-r05 | when: walls with openings are requested and stock matches R05 with a wall network and room boundaries | provides: an accepted wall-opening route from the supplied geometry]

   **Complete model**
   - [reuse skill: dependency-fp01-r09 | when: a complete model is requested and stock matches R09 with a wall network | provides: a verified route to both finished branches and accepted publication]
   - [reuse skill: dependency-fp01-r10 | when: a complete model is requested and stock matches R10 with wall footprints | provides: a verified route that reuses supplied footprints and publishes both branches]

3. **If no complete route matches, use only the evidence that applies.** Match confirmed inventory to a demonstrated step or prefix. Continue across routes only when the inventory context for the next demonstrated action is reproduced or its prerequisites are independently established. Use off-target sequences as evidence, not as work to replay. Hold a continuation supported only by tool names, descriptions, or apparent action order.

   **Door-position evidence**
   - [reuse skill: dependency-fp01-r07 | when: stock matches R07 with the west calibration | provides: a verified prefix through split axes without a tested door-resolution step]
   - [reuse skill: dependency-fp01-r13 | when: wall footprints are available or proposed for a door-position order | provides: evidence that footprints do not substitute for door positions and do not establish resolver prerequisites]

   **Room-floor evidence**
   - [reuse skill: dependency-fp01-r06 | when: stock matches R06 with the east calibration | provides: a verified prefix through wall axes with an untested floor continuation]
   - [reuse skill: dependency-fp01-r15 | when: a room-floor order has wall axes under R15 conditions | provides: evidence separating successful wall processing from the unverified floor branch]

   **Wall-opening evidence**
   - [reuse skill: dependency-fp01-r11 | when: only source sheets are supplied as in R11 | provides: a verified assembly prefix without a tested downstream wall route]
   - [reuse skill: dependency-fp01-r17 | when: stock matches R17 with the east calibration | provides: a verified prefix through split axes without a tested downstream wall sequence]
   - [reuse skill: dependency-fp01-r04 | when: the full inventory context is comparable to R04 with supplied wall footprints | provides: demonstrated door resolution and an untested extrusion-and-cutting continuation]

   **Complete-model evidence**
   - [reuse skill: dependency-fp01-r03 | when: stock matches R03 with split axes | provides: a verified wall-opening branch with the floor branch unfinished]
   - [reuse skill: dependency-fp01-r08 | when: stock matches R08 with both calibrated fragments | provides: verified production of door positions and floor slabs with finished walls still pending]
   - [reuse skill: dependency-fp01-r19 | when: stock matches R19 with the west calibration | provides: a verified prefix through the wall network with both finished branches pending]

4. **Gate one action, review its receipt, then reassess.** For processing, give the gate the named output, why it is needed, and its established inputs. For publication, give it the complete acceptance set. Reserve a call for submission and inspect only when inventory or resources need clarification.

   [reuse skill: gate-actions-on-confirmed-inventory | when: before each proposed action and after its receipt | provides: confirmed inventory updates and a decision to proceed, skip, or hold]

## Verification
Before relying on a processing result, confirm its named output in the latest inventory. If a receipt includes `available_outputs`, use that list as the full inventory; if it omits the list, retain the last confirmed inventory. Before `publish`, verify that every acceptance artifact is present. Report success only after an acceptance receipt. A rejected publication shows that the submitted inventory was insufficient; it does not undo successful processing or establish the exact acceptance set.

## Constraints / Guardrails
- A successful route shows what worked with the recorded stock. It does not prove exact prerequisites, mandatory ordering, or a minimum call count. An artifact absent during success was unnecessary under those conditions, not necessarily under different stock.
- Do not probe prerequisites with processing or readiness with publication. Repeating completed processing or attempting processing with a missing input voids the candidate. Publication ends the order even when rejected.
- Issue one action per call. Each attempt costs a call, each applied processing operation costs a work unit, and processing has no effect at zero work units. An `invalid_action_format` receipt costs a call and executes nothing; if the order remains open, continue from the last confirmed inventory. Omit unrelated branches and redundant inspections.

## Output
An accepted FP01 deliverable reached through supported missing work, or a hold that identifies the unconfirmed prerequisite or acceptance artifact preventing safe continuation.
