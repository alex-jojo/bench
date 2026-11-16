"""Legacy early-P01 compatibility only; never include this module in prompts.

GLYPHS, TRUTH, advance and diagnostics refer to legacy_P01, not suite P01.
For P01-P12 use PuzzleInstance.from_data(data, instance=...) so the selected
dataset supplies the rules and its public layout is checked against them.
"""
from __future__ import annotations

from .core import BUTTONS, advance as advance_rule, valid_state

GLYPHS = ("g2", "g3", "g1", "g2", "g1", "g3", "g3", "g2", "g1")
TILES = [
    {"button": button, "row": i // 3 + 1, "column": i % 3 + 1, "glyph": GLYPHS[i]}
    for i, button in enumerate(BUTTONS)
]
STENCILS = {
    "self": (), "right": ((0, 1),), "left": ((0, -1),),
    "up": ((-1, 0),), "down": ((1, 0),),
    "up_right": ((-1, 0), (0, 1)),
    "cross": ((-1, 0), (1, 0), (0, -1), (0, 1)),
}
# A table encodes output for (source before, neighbor before): 00,01,10,11.
OPTIONS = [("self", 10)] + [
    (stencil, table) for stencil in STENCILS if stencil != "self"
    for table in range(16) if table != 10
]
TRUTH = {"g1": ("self", 10), "g2": ("right", 6), "g3": ("left", 6)}


def advance(before, button, option=None):
    if not valid_state(before) or not isinstance(button, str) or len(button) != 1 or button not in BUTTONS:
        raise ValueError("expected nine binary characters and one button A-I")
    i = BUTTONS.index(button)
    stencil, table = TRUTH[GLYPHS[i]] if option is None else option
    # Keep the historical candidate family and metadata, but share the simulator.
    if stencil not in STENCILS:
        raise KeyError(stencil)
    return advance_rule(before, button, ('flip', stencil, table, 'clip'))


def metadata(before, button):
    i = BUTTONS.index(button)
    glyph = GLYPHS[i]
    r, c = divmod(i, 3)
    offset = 1 if glyph == "g2" else -1 if glyph == "g3" else 0
    neighbor = i + offset if offset and 0 <= c + offset < 3 else None
    return {
        "glyph": glyph, "source_before": int(before[i]),
        "neighbor_button": BUTTONS[neighbor] if neighbor is not None else None,
        "neighbor_before": int(before[neighbor]) if neighbor is not None else None,
        "scope": "self" if glyph == "g1" else "interior" if neighbor is not None else "boundary",
        "coupling_triggered": glyph != "g1" and before[i] == "1" and neighbor is not None,
        "changed_buttons": [BUTTONS[j] for j, (a, b) in enumerate(zip(before, advance(before, button))) if a != b],
    }


def board(state):
    return "\n".join(" ".join(state[i:i + 3]) for i in (0, 3, 6))


def shortcut(before, button, name):
    """Explicitly scripted competing rules, not model predictions."""
    i = BUTTONS.index(button)
    glyph = GLYPHS[i]
    if name == "self_only":
        return advance(before, button, ("self", 10))
    if name in {"always_link", "link_on_zero", "reverse_directions", "set_neighbor_one", "set_neighbor_zero"}:
        if glyph == "g1":
            return advance(before, button)
        direction = "right" if glyph == "g2" else "left"
        if name == "reverse_directions":
            direction = "left" if direction == "right" else "right"
        table = {"always_link": 5, "link_on_zero": 9, "reverse_directions": 6,
                 "set_neighbor_one": 14, "set_neighbor_zero": 2}[name]
        return advance(before, button, (direction, table))
    if name == "g1_clear_down":
        return advance(before, button, ("down", 0)) if glyph == "g1" else advance(before, button)
    if name == "g1_clear_right_when_both_one":
        return advance(before, button, ("right", 2)) if glyph == "g1" else advance(before, button)
    if name == "wrap_horizontal_edges":
        after = list(advance(before, button))
        if glyph != "g1" and before[i] == "1":
            r, c = divmod(i, 3)
            if glyph == "g3" and c == 0:
                after[r * 3 + 2] = str(1 - int(after[r * 3 + 2]))
            if glyph == "g2" and c == 2:
                after[r * 3] = str(1 - int(after[r * 3]))
        return "".join(after)
    raise ValueError("unknown scripted rule")


SHORTCUTS = (
    "self_only", "always_link", "link_on_zero", "reverse_directions",
    "set_neighbor_one", "set_neighbor_zero", "g1_clear_down",
    "g1_clear_right_when_both_one", "wrap_horizontal_edges",
)


LEGACY_ENGLISH_RULES = {
    "g1": "Flip the clicked cell and leave all other cells unchanged.",
    "g2": "Flip the clicked cell. If it was 1 before the click, also flip its right neighbor.",
    "g3": "Flip the clicked cell. If it was 1 before the click, also flip its left neighbor."
}
