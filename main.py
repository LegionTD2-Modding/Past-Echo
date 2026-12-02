"""During each build phase, the other team's last build stands on the map, as the scoreboard (Tab)
shows it: each placed fighter their last fight started with, those whose fighter fell in it
included. The game holds them as its own units, so hovering one, selecting it and its unit panel
work as for the other team's units during a fight. The next fight takes them away."""
from proleak import game, settings, world

SHOWN = settings.add("shown", True, label="Show the last build",
                     help="Off: the fog hides the other team's units through the build phase, as in the game.")

# The placed fighters standing on the map now.
shown = []


@game.on_build_phase
def build_phase():
    # The fight's build is all on the Tab by its end.
    show_last_build()


@game.on_fight_phase
def fight_phase():
    clear()


@game.on_start
def new_game():
    # A game left without its end took its units with it. Loaded in a build phase, the plugin
    # shows the last build at once.
    shown.clear()
    if world.phase == "build":
        show_last_build()


@game.on_end
def game_over():
    clear()


@SHOWN.on_change
def shown_changed(value):
    if value and world.phase == "build":
        show_last_build()
    else:
        clear()


def show_last_build():
    """Each fighter on the other team's Tab stands again as the placed fighter it fought for."""
    clear()
    if not SHOWN.value:
        return
    for player in world.enemies():
        for fighter in player.tab_build():
            stood = world.stand_in(fighter)
            if stood is not None:
                shown.append(stood)


def clear():
    for stood in shown:
        stood.remove()
    shown.clear()
