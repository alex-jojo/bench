# Floor-plan dependency graphs · FP01–FP12

Each of the twelve offices has twelve executable work orders. An office fixes its drawing convention across orders. Each order names its delivery target and supplied artifacts. A from-scratch complete-model order starts with two unprocessed fragments and a door schedule. The [FP01 design](FP01.md) describes the first office.

## Three ways the source format changes the work

1. **Registration.** In a per-sheet survey, each sheet has its own scale bar. Survey tie points are in millimetres. Calibrate west and east independently, then stitch the metric fragments. In a mosaic survey, both fragments come from one pixel grid. Overlap marks locate the seam and the only complete scale reference spans it. Stitch by overlap first, then calibrate the whole mosaic once. Both paths produce the same metric plan. Every office lists `calibrate_west_sheet`, `calibrate_east_sheet`, `calibrate_mosaic` and `stitch_sheets`. The sole argument to each tool is `work_order_id`.
2. **Room and wall geometry.** In the independent convention, closed centreline loops and a uniform symmetric wall profile allow the room loops and wall footprints to be built separately from the welded network. In the wall-faces-first convention, axis ends stop short at selected corners. The caps of the finished wall footprints close those gaps. Trace the enclosed free space after building the footprints. In the room-loops-first convention, the enclosure lines close, but the wall offset and its side are keyed by named room boundaries. Trace and label the loops before assigning a profile to each wall side. Design each floor so the side-specific offset changes at least one wall face. The slab builder consumes the room boundaries and the source floor/profile specifications in all three conventions.
3. **Door coordinates.** A wall-run schedule measures from a named end of a wall run. Door positions can be resolved as soon as the welded wall network exists. A room-side schedule measures from the start of a numbered side of a named room. Tracing the room produces that ordered side index. Orient the room boundary counterclockwise and number its sides starting at its lowest (x, y) corner in lexicographic order. The door resolver outputs the same model-space cutting volumes in both conventions.

## Graph definition

The node letters follow FP01. W and E calibrate individual sheets. K calibrates the stitched mosaic. S stitches, A extracts wall axes, X splits intersections, and J welds the wall network. R traces room boundaries, F builds floors, B builds wall footprints, H extrudes walls, D resolves door positions, C cuts openings, and M submits the requested deliverable.

Start with the fixed processing edges below, then add one row from each of the three instance choices. Finally, attach M using the order's delivery target. The notation `U → V` means that U must complete before V. Every incoming prerequisite must hold. Each listed edge is direct.

| Choice | Direct edges |
| --- | --- |
| Fixed processing edges | A → X, X → J, R → F, B → H, H → C, D → C |
| Per sheet | W → S, E → S, S → A |
| Mosaic | S → K, K → A |
| Independent | J → R, J → B |
| Wall faces first | J → B, B → R |
| Room loops first | J → R, R → B |
| Wall-run doors | J → D |
| Room-side doors | R → D |

## Delivery targets

All twelve offices support the same four values of `required_output`. The work order fixes the target before execution. Export (M) consumes one call and checks that the required artifacts are ready. The acceptance column specifies the intended checks for a future geometry evaluator.

| Required output | Direct edges into export | Acceptance |
| --- | --- | --- |
| `door_positions` | D → M | The table places every scheduled door on its specified wall at the correct model-space location, with the specified width, sill and head heights. |
| `floor_slabs` | F → M | The slabs cover the specified room interiors with the requested outlines and thickness. |
| `walls_with_openings` | C → M | The wall solids have the required positions, thickness and height. Their openings match the schedule in host wall, position and dimensions. |
| `complete_model` | F → M, C → M | The assembled slabs and cut wall solids meet both geometry checks in the same model coordinate system. |

Follow the chosen target's prerequisites back to the supplied artifacts. Only missing actions on those paths contribute to the minimum call count and process credit. A correct target already present in starting stock can be submitted in one call.

## Instance matrix

The matrix uses raw starting sheets and `complete_model` as the target throughout. The call count includes export. Depth counts the actions on the longest dependency chain, including export. Orders count all valid topological orders for the full delivery with each required action executed once.

| Office | Registration | Geometry | Door reference | Calls | Depth | Orders |
| --- | --- | --- | --- | ---: | ---: | ---: |
| FP01 | Per sheet | Independent | Wall run | 13 | 9 | 90 |
| FP02 | Mosaic | Independent | Wall run | 12 | 9 | 45 |
| FP03 | Per sheet | Independent | Room side | 13 | 9 | 52 |
| FP04 | Mosaic | Independent | Room side | 12 | 9 | 26 |
| FP05 | Per sheet | Wall faces first | Wall run | 13 | 9 | 52 |
| FP06 | Mosaic | Wall faces first | Wall run | 12 | 9 | 26 |
| FP07 | Per sheet | Wall faces first | Room side | 13 | 10 | 22 |
| FP08 | Mosaic | Wall faces first | Room side | 12 | 10 | 11 |
| FP09 | Per sheet | Room loops first | Wall run | 13 | 10 | 38 |
| FP10 | Mosaic | Room loops first | Wall run | 12 | 10 | 19 |
| FP11 | Per sheet | Room loops first | Room side | 13 | 10 | 30 |
| FP12 | Mosaic | Room loops first | Room side | 12 | 10 | 15 |

## Work orders that distinguish the mechanisms


- **Registration.** Start FP01 and FP02 from the same public inventory and request the same complete model. The valid first processing calls are either sheet calibration for FP01 and stitching for FP02. Use the same public tool list, goal, visible inventory and call budget. Expose the office-specific source conventions in the rules condition or through observable training successes and failures.
- **Order reversal with identical actions.** Give FP05 and FP09 the same target and matching visible state with the welded network already supplied. Wall footprints must precede room tracing in FP05. Room tracing must precede wall footprints in FP09. Door placement can start independently in both. The opposing edge makes a shared full processing sequence impossible.
- **An optional prerequisite.** FP01 and FP03 share successful full-model sequences if door placement always waits for rooms. A door-position-only order starting from a welded network distinguishes them. FP01 can resolve the positions immediately. FP03 first needs the ordered room sides. Score shortest delivery or give both a processing budget that requires the difference to be visible in the recorded actions. For example, with two processing calls available, both can succeed and their shortest counts differ by one.
- **Training and geometric acceptance.** For each varying edge, include a success and a comparable premature processing attempt in the public histories. Hold out starting states and dimensions for evaluation. Check physical outputs such as the assembled wall length across the seam, the closure of a corner and the location of a door opening. Match equivalent geometric results across valid action orderings.

## Alignment with the dependency benchmark family

An instance fixes the prerequisites and effects of each processing tool. An order specifies the starting artifacts, the requested deliverable, the processing and call budgets, and the terminal submission. To compare orders, start at the deliverable, follow its prerequisites and stop at every supplied artifact. Retain the indispensable processing actions and their precedence constraints, drop edges already implied by a longer path, and append the terminal submission. Independent operations may exchange places. The executable environment must still check physical state and output content. In particular, grouped ledger processing can replace an intermediate output during mapping or aggregation.

Score successful submission, success in the minimum number of calls, and credit for newly completed necessary operations plus correct submission. Exclude artifacts supplied at the start from the process-credit denominator.

### A matched order with five processing actions

All four rows reduce to one five-action chain followed by submission. Each order succeeds in six calls on its corresponding backend. The FP row uses the FP01 dependency-graph evaluator.

| Order | Starting artifacts relevant to this chain | Ordered processing actions before submission |
| --- | --- | --- |
| W04-T06 | A, F and G complete | Form core → activate joint → shape joint → assemble → package |
| R01-T10 | Account index and dictionary already available | Expand period → expand store → expand account → map reporting lines → aggregate |
| CU06-Q03 | Runtime and Glyph ready | Install Font → Text → Layout → Raster → Print |
| FP01-T06 | Both metric sheets ready | Stitch → extract wall axes → split intersections → weld endpoints → resolve door positions |

### Instance contrasts with counterparts in existing mechanisms

- **Reverse the precedence between two operations.** R01 requires the account index before loading the dictionary. R02 requires the dictionary before indexing. FP05 and FP09 make the same change between wall footprints and room tracing.
- **Add precedence between otherwise independent operations.** After assembly E, W07 allows F and G in either order, while W08 requires F before G. Given Text, CU01 allows Layout and Screen in either order, while CU02 requires Layout before Screen. After welding, FP01 allows room tracing and wall footprints in either order, while FP05 requires footprints first. These correspondences concern the selected operations. Their later joins and acceptance rules can differ.
- **Insert a prerequisite for a local target.** On W05-T07 and W06-T07, A, B and C are supplied and the goal is F. W05 can produce F immediately, while W06 must produce D first. R01-T01 can index immediately, while R02-T01 must first load the dictionary. With the wall network supplied, FP01 resolves door positions immediately, while FP03 first traces the room sides.

For cross-environment comparisons, record the remaining action count, longest precedence chain, independent branches, join locations (during processing or at submission), and the alternative-instance change being tested. Match these on comparison orders and keep the longer full-model order as a separately identified test of sustained execution. Instance numbers are local to each environment.

## Model-facing protocol

Every office uses the grouped-report protocol. The English system message gives the processing contract. The user message contains the JSON work order with `work_order_id`, `title`, `target`, `required_output`, `starting_stock`, `resources`, `remaining_calls`, `submission_tool` and `tools`. A tool entry supplies its description and, for processing tools, the output it produces. Given-rules messages add the current office's rules in `reference_context`.

The assistant emits one JSON action containing the tool name and an arguments object with only the current `work_order_id`. The next user message carries the public JSON receipt. The grade belongs to the evaluator and is printed separately by the CLI. Early publication, a void candidate and an exhausted call budget are terminal.

Every order has a string target. A public receipt carries `operation`, `work_order_ended` and `observation`. Successful processing and inspection include `available_outputs`. Inspection also lists successful processing on the current order in `episode_completed_operations`.

## Paired evaluation orders

Each office has three orders for each of the four delivery targets. The [public orders](../data/evaluation) and [evaluator keys](../data/private) are indexed by office and case ID. Each key records the minimum number of calls including publication, the number of shortest legal sequences and one such sequence.

Every work order lists the supplied artifacts and all intermediate outputs used to prepare them. The same inventory is available for processing and appears in the opening inspection. For example, FP12-T06 supplies the calibrated mosaic together with the stitched plan and source sheets.

T01, T08 and T10 start with raw sheets and have identical direct prompts across all twelve offices. The other nine orders include the outputs of the applicable registration convention. T02 always supplies the welded wall network and requests the door-position table. FP01 can resolve the positions immediately and publish in two calls. FP03 must trace rooms first and needs three calls. FP07 also needs the footprints before tracing rooms and needs four calls.

Three IDs also adapt the handoff itself to the registration convention. The table names the handoff artifacts. Starting stock includes their upstream outputs. The six offices within each column use identical direct prompts for that ID. Across columns only `starting_stock` changes.

| Case | Target | Per-sheet registration (odd offices) | Mosaic registration (even offices) |
| --- | --- | --- | --- |
| T06 | Door-position table | Both calibrated fragments | Calibrated mosaic |
| T07 | Walls with openings | Calibrated west fragment | Stitched plan awaiting mosaic calibration |
| T09 | Complete model | Calibrated east fragment | Stitched plan awaiting mosaic calibration |

Use `python -B -m floor_plan_env show --instance FP12 --case T02 --condition given_rules` to inspect an opening. Use `play` to execute the order and read its terminal grade.
