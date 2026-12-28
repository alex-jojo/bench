

When pressing K1 (AB): If AB exists, remove it; if absent, add it.
When pressing K2 (CD): If CD exists, remove it; if absent, add it.
When pressing K3 (BE): If BE exists, remove it; if absent, add it.

pressed_button -> toggle_track
    if button is K1: track is AB
    if button is K2: track is CD
    if button is K3: track is BE
    toggle presence of track
