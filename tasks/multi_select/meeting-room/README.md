# Meeting-room setup across twelve venues

**MR01** · [Training histories](../../../meeting_room_env/data/MR01/public/training/trajectories.jsonl) · [Held-out cases](../../../meeting_room_env/data/MR01/public/test/questions.jsonl) · [Protocol](../../../multi_select/README.md) · [Grader](../../../meeting_room_env/core.py) · [Native package](../../../meeting_room_env/)

For the single-response [multi-select benchmark](../../../multi_select/README.md), run `python -m multi_select messages MR01 Q01` from the repository root. The interactive environment below provides the original trajectories.

The agent prepares one room for one booking. The booking lists five independent flags and the observation lists all switches currently on. Each call sets one switch or confirms readiness. There are twelve calls including confirmation. Device settings persist across turns within an episode. Each test starts a new session.

The two baselines use the same English interface, booking, initial state and per-turn seed. The direct condition receives these inputs alone. The given-rules condition also receives the venue's full policy in its system message. Both system messages end with the single-step protocol evaluated in the MR01 trial. The public history for each venue is available separately for skill induction.

## Venue policies

The flags are P (presentation), R (remote attendees), T (training), L (large meeting) and G (breakout groups). Every venue requires the main lighting (a) and occupancy sign (b). Background music (x) and decorative lights (y) stay off. Read the four optional-device columns as conditions for turning the device on.

| Venue | Projector c | Video terminal d | Amplification e | Shared whiteboard f |
| --- | --- | --- | --- | --- |
| MR01 | P | R | T or L | R and G |
| MR02 | P | R | L | R and G |
| MR03 | P | R or T | L | G |
| MR04 | P and R | R or T | L | G |
| MR05 | P | R | T | R and G |
| MR06 | P | R | T | G |
| MR07 | P | R | T or L | G |
| MR08 | P | R or T | T or L | G |
| MR09 | P | R or T | T and no G | R and G |
| MR10 | P and no G | R or T | T and no G | R and G |
| MR11 | P | R | L and no G | G |
| MR12 | P | R | L and no G | G and no P |

Each adjacent pair differs on one device. All venues use the same twelve test bookings at the same IDs and the same starting switches on Q01 through Q11. On Q12, MR01 through MR08 start with abdxy and MR09 through MR12 start with abd. This gives every venue at least one booking where a single ready call suffices. The two venues in each pair always receive identical bookings and initial states.

| Pair | Example booking | Required on at the first venue | Required on at the second venue |
| --- | --- | --- | --- |
| MR01 / MR02 | Q07, small local training session | abe | ab |
| MR03 / MR04 | Q02, local presentation | abc | ab |
| MR05 / MR06 | Q03, local presentation with breakout groups | abc | abcf |
| MR07 / MR08 | Q07, small local training session | abe | abde |
| MR09 / MR10 | Q04, remote attendees, presentation and breakout groups | abcdf | abdf |
| MR11 / MR12 | Q04, remote attendees, presentation and breakout groups | abcdf | abcd |

Use both the venue ID and the question ID to identify an episode. Each venue has its own public training trajectories, public test cases, private policy and private answer key under its directory in `data/`.

In paired test runs, the private case JSONL records `reward` and cumulative `points` beside each public `event`. The grader uses the same first-correction rule as the training histories. Audit mode replays older records and adds missing scores. RESULTS.json includes the process totals for each case.

### Training replay format

Use `public/training/replays/R01.jsonl` through `R20.jsonl` as the training episodes. Each line contains one `request`, `response` and `event`, using the field layout of the real Qwen3-4B run. The first request contains the direct prompt, booking and initial switches. Later requests include all earlier actions and observations. Read the action from `response.choices[0].message.content`. Join the episode ID to `replays/RESULTS.json` for its binary outcome. In particular, a valid ready call acknowledges submission for both successful and failed episodes.

Each replay event has an integer `reward`, also stored as `steps[].observation.reward` in the compact history. The first correction of a switch that started in the wrong state earns 1. Repeated settings, further toggles of a credited switch, changes to an initially correct switch, invalid calls and submission earn 0. The final outcome still grades the complete configuration. Live tool feedback and the replayed model requests hide the step scores.

The action source is identified as `scripted-environment-replay`. The request parameters are fixture values. Token usage and creation time are null, and assistant content contains only the scripted action. The compact `trajectories.jsonl` contains the same 20 episodes.

Run `python meeting_room_env/recover.py meeting_room_env/data/MR10/public/training/replays` to infer device truth tables using only that directory. For each device, the solver enumerates all distinct Boolean functions depending on at most two of the five booking flags. Each successful final configuration labels all eight devices. The verifier requires exactly one surviving truth table per device, then checks it against the author policy on all 32 bookings.

## MR01 test cases

| Test | True flags | Initially on | Target on | Reason for inclusion |
| --- | --- | --- | --- | --- |
| Q01 | None | abde | ab | Remove stale devices from a basic meeting |
| Q02 | P | abde | abc | Presentation adds the projector |
| Q03 | P, G | abde | abc | Local breakout groups alone do not require the shared link |
| Q04 | P, R, G | abde | abcdf | Adding remote attendees activates two devices |
| Q05 | R | ax | abd | Remote attendance alone activates the terminal |
| Q06 | R, G | ax | abdf | Remote breakouts also require the shared link |
| Q07 | T | cefy | abe | Training alone qualifies for amplification |
| Q08 | L | cefy | abe | Large meetings also qualify |
| Q09 | T, L | cefy | abe | Both qualifications use the same amplifier |
| Q10 | P, R, G | abcdf | abcdf | Same booking as Q04, room already ready |
| Q11 | P, R, T, L, G | xy | abcdef | All eight switches must change |
| Q12 | R | abdxy | abd | Same booking as Q05, only the two distractors need switching off |

After a valid ready call, exact success requires the complete target configuration. If any extra device is on, partial credit is zero. Otherwise partial credit is the number of active target devices divided by the target size. An episode that exhausts its budget receives zero on both metrics. A switch that was already correct counts toward the final state. Intermediate mistakes can be corrected.

Each venue's 12 tests cover 10 distinct bookings. Q04/Q10 and Q05/Q12 repeat a booking with different initial switches. Ten additional bookings per venue each have a successful and a failed public replay. A failed replay differs from the correct configuration by one device. Historical records expose the outcome at termination. The suite verifier checks every terminal configuration for each of the 144 tests and uniquely recovers each device's target rule from its venue's histories among the 112 distinct Boolean functions of at most two booking attributes. The twelve sequences of test answers are distinct.

```sh
python -B -m meeting_room_env verify
python -B -m meeting_room_env verify-suite
python -B -m meeting_room_env instances
python -B -m meeting_room_env --instance MR09 messages Q04 --condition given_rules
python -B -m meeting_room_env --instance MR10 play Q10 --condition direct
```

To regenerate all fixtures, run `python -B -m meeting_room_env.build` and then `python -B -m meeting_room_env verify-suite`. Commands that select one venue default to MR01.

For paired inference, point the runner at a vLLM service exposing Qwen3-4B and use a fresh output directory:

```sh
python -B -m meeting_room_env.run_pair --instance MR09 --url http://127.0.0.1:8000 --output runs/mr09_pair --workers 12
python -B -m meeting_room_env.run_pair --instance MR09 --url http://127.0.0.1:8000 --output runs/mr09_pair --audit-only
```

Each episode saves its raw model requests, responses, and switch observations. The audit command works offline and reconstructs both metrics from these logs.
