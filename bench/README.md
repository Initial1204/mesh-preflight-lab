# Twenty bench tests for 3D printing

When a file looks right but slices wrong, start with a small input whose answer you can calculate. Each case includes an original sample, a procedure and a way to interpret a mismatch. The last five compare pairs of production scenarios.

## Offline checks

Download the [project ZIP](https://github.com/Initial1204/mesh-preflight-lab/archive/refs/heads/main.zip), extract it and open the bench directory. Run `python check.py` with Python 3.10+ and Pillow installed. The checks inspect the supplied files and recompute reference values. They do not run an online converter or simulate a printer. For a manual check, open a sample in your own software and compare it with the case notes.

The optional web tools belong to AI STL Generator. The links include campaign labels for referral measurement. All inputs are synthetic and the prices are illustrative. Created with AI assistance.

## Mesh geometry and scene placement

1. [Measure an L bracket with a missing corner](elbow.md) · [elbow.stl](samples/elbow.stl)
2. [Find a repeated roof on a closed box](double-skin.md) · [double-skin.stl](samples/double-skin.stl)
3. [Fit a tapered foot into a 25 mm recess](taper.md) · [taper.stl](samples/taper.stl)
4. [Recover inches from a fractional spacer](imperial.md) · [imperial.stl](samples/imperial.stl)
5. [Count four fins stored as one mesh](comb.md) · [comb.3mf](samples/comb.3mf)
6. [Trace a parent transform through a GLB scene](twins.md) · [twins.glb](samples/twins.glb)

## Image and vector conversion

7. [Separate a through hole from an open slot](vent.md) · [vent.png](samples/vent.png)
8. [Check the volume of a stepped vector profile](stair.md) · [stair.svg](samples/stair.svg)
9. [Keep five separate logo bars on one backing](equalizer.md) · [equalizer.png](samples/equalizer.png)
10. [Read line contrast independently of stroke width](ink.md) · [ink.png](samples/ink.png)
11. [Measure JPEG noise before it becomes texture](bars.md) · [bars.jpg](samples/bars.jpg)
12. [Read a backlit panel with a stripe target](light.md) · [light.png](samples/light.png)
13. [Protect a ring hole when resizing a tag](arrow.md) · [arrow.png](samples/arrow.png)
14. [Find the midpoint on a curved height ramp](ramp.md) · [ramp.png](samples/ramp.png)
15. [Track fine relief ridges from pixels to paths](focus.md) · [focus.png](samples/focus.png)

## Production worksheets

16. [Can four plates finish in ten hours?](queue.md) · [queue.csv](samples/queue.csv)
17. [How seven grams change a spool decision](reels.md) · [reels.csv](samples/reels.csv)
18. [Compare idle time with a heating cycle](power.md) · [power.csv](samples/power.csv)
19. [Is a heavier support layout cheaper to finish?](labor.md) · [labor.csv](samples/labor.csv)
20. [Quote six pieces with one shared packing fee](bundle.md) · [bundle.csv](samples/bundle.csv)
