# Past echo

A [ProLeak](https://github.com/LegionTD2-Modding/ProLeak) plugin for Legion TD 2. The scoreboard
(Tab) shows the other team's last build: the fighters their last fight started with, on the spots
they were built on. With this plugin that build stands on the map through each build phase, the
fighters that fell in the fight included. When the next fight starts, the real units take their
place.

The game holds each of them as one of its units, so hovering one, selecting it and its unit panel
(top left) work as they do for the other team's units during a fight, and a click elsewhere
deselects it. The panel shows the unit as it was when the last fight began.

It shows only what Tab already shows: the last build, never the current one. When a build phase
begins, the plugin reads each player's Tab build (`player.tab_build()`) and stands each fighter's
placed fighter on its spot with `world.stand_in`. Only your computer sees them, and your client
sends the game's server nothing about them.

## Settings

| Setting | |
|---|---|
| Show the last build | Off brings back the game's fog as it is. |
