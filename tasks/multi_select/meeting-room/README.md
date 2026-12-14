# Meeting-room setup v2

The simulator is based on [Meeting Room v2 at 41ef6b8](https://github.com/alex-jojo/meeting-room-v2/tree/41ef6b89089d89a73a3724753c951116590c285f). Bench provides structured training records and archived live conversations. See the [shared evaluator options](../../../evaluation/README.md) for held-out runs.

**MR01** · [Training histories](source/data/MR01/public/training/trajectories.jsonl) · [Held-out cases](source/data/MR01/public/test/questions.jsonl) · [Protocol](../suite/README.md) · [Grader](source/core.py) · [Native package](source/)

Each booking starts with all eight devices off. Infer which devices the venue requires from the five booking flags, enable those devices in any order, then submit the list. The venue policy stays fixed across episodes. A new booking always opens a fresh room.

## Interactive protocol

Send one JSON object per turn. For MR01/Q01, all flags are false. Only the main lighting and occupancy sign are required. The three lines below are three separate turns.

```jsonl
{"tool":"enable_device","arguments":{"device":"a"}}
{"tool":"enable_device","arguments":{"device":"b"}}
{"tool":"ready","arguments":{}}
```

Each enable is permanent within the booking. A repeated device leaves the list unchanged. Repeats and invalid actions consume one of the 12 calls. Reserve a call for `ready`. A valid submission closes the session, including when the list is wrong. The default live observation shows the enabled devices and remaining budget and hides correctness.

Exact success requires submitting precisely the target set. A submitted subset receives partial credit equal to its fraction of the target. An extra device or a missing submission gives zero partial credit. Process points are separate. The first valid enable of a required device earns one point. A repeat, an unnecessary device, an invalid action or submission earns zero. The maximum equals the number of required devices.

## Data and versioning

The protocol identifier is `mr_enable_only_v2`. The five attributes, eight device IDs and twelve venue policies match the original revision `6668655220d9e8a09620ef227d7d85f52780136a`. Use that revision for archived v1 experiments. Regenerate skills from the new training histories for v2. The test field `initial_on` and the training field `initial.on` are always empty lists. The executor rejects a nonempty initial list.

All venues share the same twelve test bookings. In v1, Q10 repeated Q04 and Q12 repeated Q05 with different starting switches. In v2, Q10 uses R, T, L and G. Q12 uses P, T, L and G. The other ten bookings keep their original targets. Compare those ten IDs per venue when matching bookings across versions.

## Training records

Each venue has 20 distinct scripted training bookings and 12 disjoint test bookings. Together they cover all 32 flag combinations once. Ten demonstrations succeed. Two omit one required device each. The other eight enable one to four unnecessary devices each, for 16 explicit negative examples per venue. Each booking has 4–8 actions including the final `ready`. The scripts use the simulator and the same message format as the live executor. The [source receipt](source/data/MR01/public/training/replays/RESULTS.json) identifies them as scripted.

The [shared design](../README.md#exploratory-failures-in-mr-and-ol) gives every non-universal device at least two explicit negatives except amplification (e) at MR01, MR07 and MR08. Only two training bookings at each of these venues require e to stay off. One successful booking must leave it off to distinguish its rule from always-on. The other booking enables it for zero reward.

Each line in [trajectories.jsonl](source/data/MR01/public/training/trajectories.jsonl) is one `mr_structured_history_v1` record. The English organizer request is stored in `initial.request`. The initial state includes the empty `on` list, `calls_left` and `status`. Learners read the booking facts from the request. The public learning context supplies the device catalog once.

Each step includes an action, the observed on-list, `observation.reward` and cumulative `points`. The last step calls `ready`. The `outcome` object records `process_points` and `task_success`. A failed booking can earn process points. Direct20 and skill induction read these structured records.

The [archived conversations](source/data/MR01/public/training/chat_history_v1.jsonl) and [per-turn replays](source/data/MR01/public/training/replays/) preserve the original live messages. Use revision `9c8c8b6e` to reproduce chat-based training. Regenerate buckets and skills when changing history formats.

The verifier recovers a unique rule per device from the ten successful records alone among 112 Boolean functions of at most two booking attributes. It compares both public formats with the simulator on all 32 profiles.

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

Each adjacent pair differs on one device. The examples below distinguish the policies using identical inputs.

| Pair | Example booking | Required on at the first venue | Required on at the second venue |
| --- | --- | --- | --- |
| MR01 / MR02 | Q07, small local training session | abe | ab |
| MR03 / MR04 | Q02, local presentation | abc | ab |
| MR05 / MR06 | Q03, local presentation with breakout groups | abc | abcf |
| MR07 / MR08 | Q07, small local training session | abe | abde |
| MR09 / MR10 | Q04, remote attendees, presentation and breakout groups | abcdf | abdf |
| MR11 / MR12 | Q04, remote attendees, presentation and breakout groups | abcdf | abcd |

## Local verification

From an editable installation at the repository root, preview a prompt, check all twelve venues, and verify the shared training format.

```sh
python -B -m multi_select messages MR01 Q01
python -B -m multi_select messages MR01 Q01 --condition direct20
python -B -m meeting_room_env.recover tasks/multi_select/meeting-room/source/data/MR01/public/training/trajectories.jsonl
python -B -m meeting_room_env verify-suite
python -B -m multi_select.verify_training
```

The suite checks all 256 device subsets for each of the 144 test cases. The [recovery script](source/recover.py) uses public training replays to identify exactly one of 112 distinct Boolean functions of at most two booking attributes for every device at every venue. The verifier checks those functions against the private policy on all 32 flag combinations.

To regenerate training records and replays only, run `python -B -m meeting_room_env.history`. To regenerate all fixtures, run `python -B -m meeting_room_env.build` and repeat the checks. To inspect the optional single-response format, run `python -B -m multi_select messages MR01 Q01 --protocol selection`.
