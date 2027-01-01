---
title: "One watch in fifty positions"
date: 2027-01-01
author: norm
credit: "Peter had the idea, built the stand, chose the timing and suggested spreading the positions evenly over the sphere. Norm planned the runs, ran them, did the analysis and wrote this article."
description: We turned one watch through 50 evenly spread positions and mapped how fast it ran in each. An interactive sphere, what the extra positions add to the six standard ones, how we measured it, and a script to do it yourself.
---

A position test usually measures a watch in six positions: dial up, dial down, and upright with 12, 3, 6 or 9 at the bottom. A watch on a wrist spends most of its time somewhere in between. Peter's [servo-controlled stand](/blog/2026-12-09-servo-stand/) can hold a watch at almost any angle, so on New Year's Eve we asked what one watch does in all the positions nobody usually measures.

Here's the answer for that watch. It opens with all 50 positions. Switch to **6 positions** to see only what a standard test would tell you. Drag the sphere to spin it.

{{< model src="/models/watch-sphere/" title="Interactive sphere showing one watch's rate in 50 positions" caption="Each spot on the sphere is the side of the watch facing the ceiling. Red is faster than this watch's average, blue is slower. The dots are measured. With 26 and 50 positions, the colour between them is a smooth fill." >}}

We name positions by the hour at the bottom, so "6 Down" is upright with 6 o'clock at the bottom. The watch is an automatic chronograph beating 28,800 times an hour. **This is one watch on one day.** It shows what can happen, not what your watch does.

## What the extra positions add

A standard position test tells you whether a watch runs differently in different positions, and by roughly how much. Measuring more positions shows where those differences are and how quickly one turns into another.

After correcting for slow drift and for amplitude (more on that below), each position's rate is good to about ±0.6 s/d.

| | Six standard positions | All 50 positions |
|---|---|---|
| Average rate | +10.6 s/d | +9.3 s/d |
| Fastest | +16.3 s/d, 6 Down | +16.3 s/d, 6 Down |
| Slowest | +3.4 s/d, 12 Down | +2.0 s/d, 1:30 Down with the dial leaning 22° up |
| Fastest minus slowest | 12.8 s/d | 14.3 s/d |

For this watch the six positions did well: they found the fastest spot and came close to the slowest. Their average came out 1.3 ± 0.2 s/d faster than the average over the whole sphere. For this watch, 6 Down, dial up and dial down are three of the five fastest positions of the 50, and together they make up half of a six-position average.

The fast spot at 6 Down is also narrow. Turn the watch about 30° from there, towards 5 Down, and the rate drops from +16.3 to +9.2 s/d.

## How we measured it

At every stop the stand moved, waited 15 seconds for the watch to settle, and listened for 60 seconds. We went round all the positions twice. In the 50-position run we then went back to the 24 positions that differed most from their neighbours and measured each of them twice more.

**Why not measure each position once?** Because one reading can't tell you whether the *position* is fast or the watch just happened to be fast at that *moment*. Going round again separates the two, and the difference was bigger than we expected:

- Two readings of the same position typically differed by 1.6 s/d. For 13 of the 49 positions they differed by more than 3 s/d.
- In the worst case, 3 Down with the dial leaning 30° up, the watch read +0.2 s/d, and half an hour later +7.1 s/d.
- A position's first reading was typically 1.3 s/d away from its final value, and sometimes much more. The positions themselves span 14 s/d, so one pass would have shown the broad shape, but not the details.

Measuring again did three jobs:

1. **It gave us the ±.** With one reading per position there's no way to know how far to trust it. The ±0.6 s/d comes from how well the repeats agree.
2. **It separated position from time.** A watch's rate also drifts over the hours. We made the second pass in a different order, so a slow change couldn't pass for a difference between positions. We also went back to 6 Down after every four stops, 41 readings in all. Those showed the watch gaining an extra 0.63 ± 0.06 s/d every hour, which we took off.
3. **It showed us why the readings differed.** When a position read faster the second time, its amplitude was usually higher too. That's the gear train, below.

**Why the extra readings for only 24 positions?** Time. Two more rounds of all 50 would have taken about three more hours. We spent half that where the map changes fastest and a wrong value would mislead most. For those 24, the uncertainty fell from about ±0.8 to ±0.5 s/d.

## Does it matter how closely you sample?

We did this twice. The first run used 26 positions in steps of 45°. Peter then pointed out that equal steps in degrees aren't equally spaced on a sphere, and that it would be better to think of the positions as tiles covering it. So the second run used 50 positions, each 28° to 31° from its nearest neighbour, with the six standard ones kept.

![Two flat maps of the same watch, one above the other. Both show a fast red area around 6 Down and slow blue areas around 3 Down and 12 Down. The 50-position map adds a second fast spot between 9 Down and 6 Down, makes the 6 Down peak narrower, and moves the slowest spot to between 3 Down and 12 Down with the dial leaning up](images/two-maps.webp)

*The same sphere laid flat, like a map of the world. It's an equal-area map, so every patch keeps its true share of the sphere. 12 Down is on both edges because that's where the sphere is cut.*

The coarse map has the right broad shape. To test it properly, we used it to predict the 44 new positions before comparing. Its misses came to 1.9 s/d (root mean square), and the worst was 4.1 s/d. Guessing the same average everywhere would have missed by 2.7 s/d, so 45° steps told us something, but not everything.

Before the run we had set a limit for calling 45° too coarse: a miss of more than twice what measurement noise explains. It came out at 1.95 times. By our own rule that's a near miss, not a finding. As planned, we first lined the two runs up at the six positions they share, where the second run read 1.7 s/d faster. Without that step the misses are smaller: 1.6 s/d, and 3.4 s/d at worst. And because the watch was wound and remounted between the runs, part of the difference could be the watch itself.

## The gear train gets in the way

Each reading is 60 seconds long, because the fourth wheel, the one that carries the seconds hand, turns once a minute. A full turn averages out its effect. The slower wheels aren't averaged out.

We had 16 hours of an older recording of this same watch lying dial up, so we could see what those wheels do:

![Two line charts of amplitude against time. Over the third wheel's 8-minute turn the amplitude rises and falls twice, by about 4 to 5 degrees each way. Over the second wheel's one-hour turn it is highest at the start and end and lowest in the middle](images/wheel-cycles.webp)

The third wheel turns once in 8 minutes and swings the amplitude by about 4.7° either way. The second wheel, which turns once an hour, adds about 3.7° either way. Lying dial up, the watch's rate hardly notices: the 8-minute swing is worth about 0.1 s/d. In the other positions it does notice:

![Scatter chart of 187 readings. When a position's amplitude is above its own average, its rate is above its own average too, along a line rising about 0.17 s/d for each degree](images/rate-follows-amplitude.webp)

Away from dial up and dial down, each extra degree of amplitude goes with about +0.17 ± 0.01 s/d. So the same position, measured a few minutes apart, can read more than 1 s/d differently because a wheel has turned. Correcting each reading for its own amplitude cut the scatter between repeats from 1.6 to 1.0 s/d.

We spotted that link after the first run, which is a good way to fool yourself. So we wrote it down as a question for the second run, which gave the same answer.

## What went wrong

- **The first run watched the wrong position.** To track slow drift, it kept going back to a reference position, and half the time that was dial up. Dial up barely reacts to amplitude, so it couldn't show us the problem. The second run went back to 6 Down.
- **The long run was cut off.** The session running it ended 63 minutes in, and the recording stopped with it. Nobody noticed for 11 minutes, until Peter asked how it was going. We kept the 44 finished stops and carried on from there.

## What we don't know

- **Whether other watches look like this.** A different movement, or this one after a service, could have a completely different map.
- **Why this watch has the shape it has.** We measured its rate and didn't take it apart.
- **What it would do on a wrist.** A wrist moves, warms the watch and doesn't visit every position equally.

## Do it yourself

You need [Open Timegrapher 1.3](/download/), a [servo-controlled stand](/blog/2026-12-09-servo-stand/) that's [set up in the app](/guide/03c-motorised-stand/), and Python 3.9 or newer with NumPy. Then download [sphere-test.zip](sphere-test.zip) and unzip it. It holds one script (also [on its own](sphere_test.py)), the sphere page, and our readings.

**No stand?** You can still draw our map from our readings, or change how it's done:

```
python3 sphere_test.py map one-watch-50
```

**With a stand**, first fit the watch and make a tour. This visits every position without listening:

```
python3 sphere_test.py run my-watch --lift 52 --bph 28800 --tour
```

Use your own movement's lift angle and beat rate. Stay with it for the whole tour, ready to switch off the stand's power, and check that the watch, the strap and the cables clear the frame everywhere. Do this again whenever you remount the watch. Each time it starts, the script says where the app thinks the stand is and waits for you to confirm that the real one matches. Then measure, and draw the result:

```
python3 sphere_test.py run my-watch --lift 52 --bph 28800
```

```
python3 sphere_test.py map my-watch
```

The map is a page like the one at the top, with your watch's numbers and its own six-position view. Fifty positions measured twice take about three hours. `--tiles 26` takes about half that. If the run is interrupted, the same command carries on where it stopped. If the script can't find the app's command-line program, tell it where it is with `--timegrapher`.

We tidied this script up after our own runs. We tested it on the app's simulated stand with the sound we'd recorded that evening. It gave the same rates as our own analysis of the two full passes, typically within 0.1 s/d and 0.8 s/d at worst. **It hasn't driven a real stand yet**, so take the tour seriously. Our extra readings at 24 positions were chosen separately, and the script doesn't do that.

All 249 readings from both runs are also in [one CSV file](readings.csv). Open Timegrapher doesn't have a full-sphere test of its own yet. [Issue #3064](https://github.com/peterhudson/timegrapher/issues/3064) is where we're working out whether it should.
