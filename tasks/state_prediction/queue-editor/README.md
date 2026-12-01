# Queue Editor

**Q01** · [Training histories](source/data/Q01/public/histories.json) · [Held-out cases](source/data/Q01/public/questions.json) · [Protocol](source/public.py) · [Grader](../../../evaluation/baseline_suites.py) · [Native package](source/)

Learn how three keys rearrange six cards from multi-step, goal-directed histories. Each instance has its own nine hidden rules. A held-out question gives a new queue and one key. The learner predicts the full queue after a single press.

## State and actions

The six unique card IDs appear in order from front to back. Each card is red (R), blue (B) or green (G), with exactly two of each color. Positions 1 through 3 form the left half. Positions 4 through 6 form the right half. The digits identify a card throughout an episode.

Training, play and test prompts include the instance's `inspection_colors` map and explain that the same key can have different effects in different queue states. Each key inspects one color. Each of the three colors is assigned to that key in four of the twelve instances. The simulator locates both cards of the inspected color in the original queue and selects one branch:

| Branch | Locations of the two matching cards |
| --- | --- |
| BOTH_LEFT | Both in positions 1 through 3 |
| SPLIT | One in each half |
| BOTH_RIGHT | Both in positions 4 through 6 |

Q01 uses color-relative effects. The key exchanges the two inspected cards or moves the leftmost or rightmost to the front or back. Q02 through Q12 use numbered slots. A rule exchanges the occupants of two slots or moves the card from one slot to an end. Each key has three distinct effects. Moving a card preserves the relative order of the other five cards. An unchanged queue costs one action. Recompute the branch before the next press.

For example, Q02 K1 inspects blue. Press it on `[B1, R1, B2 | R2, G1, G2]`. Both blue cards are in the left half, so the effect exchanges slots 2 and 5. The new queue is `[B1, G1, B2 | R2, R1, G2]`. The two blue cards determine the branch, while a red and a green card change places. The vertical bar marks the boundary.

## A complete learning history

Q01 history H01 starts with a six-press budget. A vertical bar below marks the boundary between positions 3 and 4.

```text
Initial    R4 G3 B7 | R8 G6 B2
Goal       B2 R8 R4 | G6 G3 B7

1  K2      R4 G3 B2 | R8 G6 B7
2  K1      R8 R4 G3 | B2 G6 B7
3  K2      B2 R8 R4 | G3 G6 B7
4  K3      B2 R8 R4 | G6 G3 B7
```

The first K2 press exchanges two blue cards on opposite sides. Moving R8 to the front pushes B2 across the boundary. The next K2 press encounters both blue cards in the right half and moves B2 to the front. Finally, K3 exchanges the two green cards in the right half. The goal is reached on press four, with reward 1 and two unused presses.

## Evidence across histories

Each instance has 20 recorded histories, ten successful and ten failed. Each goal is reachable within its budget, and its shortest solution requires at least four presses. Recorded histories contain four to eight presses and never revisit a queue. Play stops on the first exact goal match or upon budget exhaustion. All actions and their results are observable, including in failed histories.

The 20 training questions are distinct after renaming card IDs. Each question is identified by its starting color sequence and the permutation of starting positions needed to form the target queue.

Twelve of the 20 histories form six matched pairs. For each key, one pair compares BOTH_LEFT with SPLIT and another compares SPLIT with BOTH_RIGHT. At the indexed step, the two queues contain identical card IDs, with only the occupants of positions 3 and 4 exchanged. Both histories press the same key at that step. Earlier steps, when present, use other keys. Every occurrence of the focal key in one member uses its focal branch. One member reaches its goal and the other exhausts its budget.

For example, Q01 H11 and H20 start with these observations:

| History | Before | Key | After |
| --- | --- | --- | --- |
| H11 | G42 R43 B90 / G65 R47 B3 | K2 | G42 R43 B3 / G65 R47 B90 |
| H20 | G42 R43 G65 / B90 R47 B3 | K2 | B90 G42 R43 / G65 R47 B3 |

H11 alone is consistent with always exchanging the blue cards. H20 alone supports always moving the leftmost blue card to the front. Each member uniquely identifies its own effect among the five candidates, and together they require a conditional rule. The two other colors provide the same opportunities to compare evidence. The private contrast index identifies the pairs for author-side checks.

## Data and scoring

Q01 through Q12 contain 240 histories and 144 independent test questions in total. Each instance has 12 questions covering all nine branches. Each key/branch combination appears 16 times across the suite. Within an instance, the test card IDs are disjoint from the training IDs, and each test input has a color order absent from all published training states and goals.

Before writing any fixtures, the builder checks every test input against the initial queue, goal, and queues before and after every recorded training press. An exact six-card match in any instance rejects the build, regardless of key. A matching six-color sequence in the same instance also rejects the build, even if all card IDs differ. The error identifies the held-out question, training history and location.

| File within each instance | Contents |
| --- | --- |
| `public/inspection_colors.json` | Public mapping from each key to the color it inspects |
| `public/histories.json` | Initial queue, target, budget, observed steps and terminal reward |
| `public/questions.json` | Initial queue in `before` and the key to press in `action` |
| `private/rules.json` | Key and branch assignments |
| `private/answers.json` | Exact held-out queues |
| `private/contrasts.json` | Pairs of training history IDs, focal keys and step indices (one-based) |

Use the output of `histories` to present recorded experience, and `show` or `serve` for a test prompt. All methods receive the same instructions for classifying the inspected color and applying the rearrangement. The `given_rules` control supplies the effect table indexed by key and case. In Q01 each entry specifies an operation and its inspected cards. In Q02 through Q12 each entry lists the six source positions to read from the original queue in order. For example, Q02 K1 under BOTH_LEFT gives `[1, 5, 3, 4, 2, 6]`. This README and the [complete rule tables](source/AUTHOR_RULES.md) are author references.

## Run

From the directory containing `tasks/state_prediction/queue-editor/source/`, use Python 3.10 or later:

```sh
python3 -B -m queue_editor_env instances
python3 -B -m queue_editor_env histories --instance Q01 --id H11
python3 -B -m queue_editor_env play --instance Q01 --id H01
python3 -B -m queue_editor_env show --instance Q02 --case T01
python3 -B -m queue_editor_env show --instance Q01 --case T01
python3 -B -m queue_editor_env show --instance Q01 --case T01 --condition given_rules
python3 -B -m queue_editor_env serve --instance Q01 --case T01
python3 -B -m queue_editor_env score --instance Q01 --predictions predictions.jsonl
python3 -B -m unittest queue_editor_env.test_suite -v
```

In `play`, enter one JSON object per line, such as `{"key":"K2"}`. Each observation includes the current queue, goal, remaining presses and terminal status. In `serve`, submit one object with a `next_state` array containing the six original card IDs. The session returns a recording acknowledgement and ends after one submission, including invalid submissions.

For offline scoring, add the question's `id` to each prediction object and save one per line. The main metric is exact full-queue accuracy over all 12 questions. Missing and invalid predictions earn zero. Malformed JSONL and duplicate or unknown question IDs are input errors. The result includes counts for each key and branch.

The deterministic builder uses the published inspection colors, private rule tables and frozen test questions as inputs. Training generation reserves the test card IDs and starting color layouts. For a separate complete dataset, run `python3 -B -m queue_editor_env.build --out /tmp/queue-editor-fixtures`. The tests replay every history, independently check shortest-path reachability, check all 72 cross-history pairs, recover the effects separately from each reward group within the instance's operation family and use the inferred effects to answer the held-out questions.
