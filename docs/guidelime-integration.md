# Guidelime targeting on WoW Forever

Guidelime 6.026 exposes guide registration through `Guidelime.registerGuide`. Its current step data lives in its private addon namespace. Next! reads the active NPC targets that Guidelime exposes on its numbered target buttons. The button fields are an implementation detail and should be checked against new Guidelime versions. [Guidelime target button source](https://github.com/max-ri/Guidelime/blob/07d634a34cf5e53ae067e49700ef544fbad5b85e/Guidelime/ActionButtons.lua#L220-L372)

Enable target buttons in Guidelime. Quest pickup, turn-in and kill steps contribute targets when the guide generates an NPC target button. Next! reads the localized name and NPC ID where available. Coordinates alone produce no candidate. Next! builds its own targeting macro and uses its normal coordinate ranking and marker settings.

For a live check, load a Forever guide with an acceptance or turn-in step, a named kill step, and a travel-only step. Use the Next! master button or its hotkey on each step. Change guides and verify that the master button uses the new guide’s targets.
