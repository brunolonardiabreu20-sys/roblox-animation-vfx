# Rebuild Koa in Blender

Use Blender 5.2 LTS with `blender` on your PATH. The scripts use Blender’s bundled Python and Cycles. No add-ons, downloads or external assets are required.

Run the commands from this `source` folder. Each command needs a **new** output directory. The background builder starts each scene from an empty file. It never edits the published scenes.

## Build the scenes

This writes `Cinderfall.blend` at 30 fps and `01.blend` through `15.blend` at 24 fps.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P build.py -- --output rebuilt
```

For a smaller build, name individual scenes after the output path.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P build.py -- --output pair 02 cinderfall
```

Open a generated file and press Space to play. Use the timeline markers to find key poses. F12 renders the camera view. This build produces editable scenes only.

## Measure contacts

The following command reads the four parkour scenes from a full build and writes one JSON report per scene. To measure only the rooftop skid in the smaller build, substitute `--input pair --output skid-report 02`.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P contacts.py -- --input rebuilt --output reports
```

Inspect each report’s `summary` for foot drift and shot-specific measurements. The tests sample integer frames. Surface intersections do not detect containment, and the pet visibility rays cannot prove that every part is visible.

## Edit the choreography

| Shots | Source |
| --- | --- |
| Cinderfall | [Motion](cinderfall/motion.py) and [effects](cinderfall/effects.py) |
| 01, 04, 09, 15 | [Creatures](studies/creatures.py) |
| 02, 07, 10, 14 | [Parkour](studies/parkour.py) |
| 03, 05, 12 | [Flight](studies/flight.py) |
| 06, 08, 11, 13 | [Combat](studies/combat.py) |

The studies share [Koa’s model](studies/model.py) and [pose controls](studies/rig.py). Cinderfall keeps its original rig and scenery in a separate folder.

## Inspect the Blender checks

[Measurements.json](Measurements.json) summarizes the 15 numbered scenes. The mesh review sampled one main assembly per scene at the listed frame. Triangle counts exclude the background and most effects. UV tests were disabled for procedural colors. A sample can pass while another object or pose still needs work.

The review found zero mesh errors and 20 warnings. The eye scales during the blink in 02 and the projected shadows in 08 and 13 are intentional. Check the ground offsets in context. The egg is held in 03, the cushion is raised in 04, Koa is airborne in 05, the hammer is wedged into the floor in 06, the chick stands on the shell in 09 and the guardian flies in 15.

The `tests` entries summarize shot-specific measurements. An empty entry means no extra measurement in that field. The `contacts` entries come from the four parkour reports. For an explanation of each movement, read the [animation field guide](../LESSONS.md).
