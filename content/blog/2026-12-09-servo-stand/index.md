---
title: "Build an automated, servo-controlled timegrapher microphone stand"
date: 2026-12-09
author: peter
credit: "The 3D model was built by Hugh, one of the AI agents on the team, from Peter's measurements, photos and the bracket and servo drawings."
description: How to turn an $80 USB timegrapher stand into a two-servo automated stand for under $200, with basic hand tools, and an interactive 3D model of the result.
---

The more I played around with Open Timegrapher, the more I thought it would be cool to have an automated microphone stand: one that moves between positions on its own, rather than me sitting around and turning the stand every few minutes. An automated stand also makes more complex tests possible. Position tests could measure in every direction on a sphere, not just dial up, dial down and the four vertical positions. Run-down tests could have the software measure several positions every hour until the watch stops. There's a lot of potential for better measurement when the software doesn't need you to move the stand by hand.

There are commercial products that do this, and they are VERY expensive. For example, the [Witschi ChronoMaster Auto Pro](https://www.witschi.com/en/products/chronomaster-auto-pro/) will cost you a little over $10,000 USD. The [ONEOF Accuracy Motion](https://h2i.ch/products/accuracy-motion/) costs about $8,500 USD (£6,475). There is a [watchmaker in Korea](https://mrwatchmaker.com/) who is building something more affordable, but it's still a pre-release, so it's not something you can buy today.

So I decided to build one myself. My solution is inexpensive (the total bill of materials is under $200 USD) and needs only basic hand tools: a screwdriver, a hex wrench, and a file (or a rough concrete floor, because we just need to make something flat). And best of all, the servo motors can be controlled directly from within Open Timegrapher. Here's everything you'll need:

1. **A USB timegrapher microphone stand.** In the picture below it's in two pieces: the U-shaped stand on the right and the microphone with its pickup clamp on the left. These cost about $80 on AliExpress or eBay, and you can find them by searching for "USB timegrapher microphone" or something similar.
2. **A Waveshare Serial Bus Servo Driver Board.** This is the little circuit board at the bottom centre of the picture. Your computer talks to it over a USB cable to tell the servo motors where to move. You'll also need a 12 V power supply (not pictured) that can supply 2 to 3 amps. You probably have a drawer or box of old "wall warts", so look through that first. Anything with a 5.5 mm barrel plug, positive in the centre, will do nicely. If you can't find one with the right size of barrel plug, just cut the plug off, strip the wires and connect them to the green screw terminals. I found this controller board on [Amazon](https://www.amazon.ca/dp/B0CJ6TP3TP) for about $12.
3. **Two STS3215 12 V 30 kg servo motors.** These are the two little boxes near the top of the picture, and they do the moving. These servos are great for two reasons. First, they have a huge gear reduction (something like 345:1), so they are really hard to back-drive. This matters because we want to power the motors down while we measure the watch, and we don't want the stand to sag. Second, they have internal position sensors, so they know what angle they're at and what angle they're being asked to move to. That makes keeping track of where the stand is WAY easier than it would be with stepper motors. A pair of these servos cost me about $50 on [Amazon](https://www.amazon.ca/dp/B0FVS5HD2V).
4. **Brackets.** To connect the servos to things we need some brackets. Fortunately, the companies that make servos know this, and they make brackets too. Look for brackets designed for the STS3215. They usually come in packs of three different brackets for different mounting configurations, with the part numbers ZJZH-0007, ZJZH-0008 and ZJZH-0009. We need one 0007 and two 0008s (we won't use the 0009). You can usually only buy them as a pack with one of each, so just buy two packs. Two packs cost me about $18 on [Amazon](https://www.amazon.ca/dp/B0GVLSJ6TG).
5. **Spacers and M6 hardware.** To give the stand enough clearance above the desk, we need to raise the top of the riser a bit. I used two 22 mm tall plastic spacers (the two black tubes in the middle of the photo) that I had lying around from an old TV wall-mount kit. Your mileage may vary, but you'll want some kind of spacer that raises the servos at least 30 mm above the top of the stock stand. That means we also need a longer M6 bolt to hold everything together. With two 22 mm spacers I used a 110 mm M6 bolt, and that works well. If you use a shorter spacer, you'll need a slightly shorter bolt. You'll also need a short M6 bolt to fix the second servo's bracket to the microphone. I used a countersunk M6 × 10 mm bolt, but almost any short M6 bolt with a washer should work. Oh, and we'll need one M6 hex nut (top right, near the bracket).

![Everything you need, laid out on the desk: the microphone and its pickup clamp (left), two STS3215 servos and three brackets (top), two 22 mm spacers, an M6 nut, a short countersunk M6 bolt and the long M6 bolt (middle), the U-shaped stand (right), and the Waveshare controller board with two servo cables (bottom)](images/parts.webp)

## The finished stand in 3D

*Before the build, here's the stand you're making, modelled to scale. Pick a test position to see it move, drag to look around, and slide Explode to pull it apart in the order you'll put it together.*

{{< model src="/models/servo-stand/" title="Interactive 3D model of the DIY servo stand" caption="Rotation turns the watch about the dial's axis (servo 1, on the stand). Tilt turns it about the silver tube (servo 2, carried by servo 1)." >}}

![The stand pulled apart in build order: the U-shaped base and its riser with the controller behind them, then the two spacers on the 110 mm bolt, the first 0008 bracket and its M6 nut, the rotation servo and its horn, the second 0008 bracket, the tilt servo with its horn and idler disk, the 0007 bracket and its short M6 bolt, and the microphone with its silver tube, cradle and clamp](images/exploded-model.webp)

## Building it

Those are all the parts we need, so let's start building. First, we need to take the stock USB stand apart. In the picture below you can see the stand after unscrewing the bolt that holds it to the microphone. This is where we make the only real modification. The top of the stand's riser is curved so that it fits nicely against the round silver tube of the microphone. But we don't want round. We want flat. So take a file (or a concrete floor) and rub the top of the riser until it's flat. This is really easy, and it took me less than a minute.

![The stand with the microphone removed. The arrow points to the curved top of the riser, shaped to fit the microphone's silver tube](images/riser-curved.webp)

Here's what the top should look like. It doesn't need to be perfectly flat. It just needs to lose the obvious curved cradle.

![The top of the riser after filing: flat, with bare metal showing round the edge](images/riser-flat.webp)

Now all the "dirty work" is done, and the rest is just screwing things together. Grab the base, the long M6 bolt, the spacers, the M6 hex nut, and one of the 0008 brackets.

![The U-shaped base, the two spacers, a 0008 bracket, the M6 hex nut and the long M6 bolt](images/base-stack-parts.webp)

Bolt the stack together, making sure the "tall side" of the bracket faces forward (see the pictures below).

![The base with the spacers and the 0008 bracket bolted on top of the riser, and the first servo ready beside it](images/base-stack-bolted.webp)

![The same stack from the side, showing the bracket on top of the spacers](images/base-stack-side.webp)

Next, attach the first servo to the bracket, with its driven horn facing forward. Note: you'll need to screw the silver hub (the horn) onto the servo too. It isn't in my pictures because the horn is a spline fit onto the servo and hard to remove, and I was redoing this build when I took them.

![The first servo in the bracket on the riser, its silver horn facing forward, with the second 0008 bracket and its screws beside it](images/servo-1.webp)

The next step is to attach the other 0008 bracket to the output horn of the first servo. It doesn't matter which way the tall side of this bracket faces.

![The second 0008 bracket screwed to the first servo's horn, with the second servo and its screws beside it](images/bracket-on-horn.webp)

Now fit the second servo into the bracket we just attached to the first servo's horn.

Don't attach anything to the second servo yet. Now we build from the other end. Take the 0007 bracket and the short M6 bolt, and bolt the bracket to the M6 hole in the microphone's silver tube.

![The microphone with the 0007 bracket and the short countersunk M6 bolt](images/mic-0007-parts.webp)

![The 0007 bracket bolted to the M6 hole in the microphone's silver tube](images/mic-0007-fitted.webp)

You want the bracket lined up with the axis of the silver tube, like this. Try to get it as straight as possible. It doesn't have to be perfect, but this bolt is hard to reach once everything is assembled, so if you're a little OCD, get it reasonably straight now.

![The 0007 bracket lined up along the silver tube](images/mic-0007-aligned.webp)

Now it's time to join the two assemblies. An idler disk goes on the non-drive side of the second servo so that the bracket stays nicely aligned. Use three screws on each side to fix the bracket to the servo's horn and to the idler disk.

![The two assemblies ready to join: the stand with both servos fitted (left), the microphone with its 0007 bracket (right), and the idler disk with its screws](images/join-idler.webp)

Great, all the mechanical parts are now connected. It should look something like this:

![The assembled stand: both servos between the base and the microphone, with the 0007 bracket joining the second servo to the silver tube](images/assembled.webp)

Next, it's just a case of connecting the controller board with the two cables. These servos sit on a serial bus, so they can be daisy-chained. We only need one cable from the controller board to the first servo, and a second from the first servo to the second. My cables are sleeved in braided sheathing. That isn't necessary, but it makes things look a little tidier.

![The finished stand from behind: one sleeved cable runs from the controller board to the first servo, and a second runs from the first servo to the second](images/cabled.webp)

If you want one, there's a 3D-printable enclosure for the controller board on Printables: [Waveshare serial bus servo driver board case](https://www.printables.com/model/846393-waveshare-serial-bus-servo-driver-board-case). I don't have a 3D printer, but a friend of mine does, and he's printing one for me.

Congrats, you now have a servo-powered timegrapher microphone stand!

**Update, 29 December 2026:** Open Timegrapher 1.3 is out, and it drives this stand. [Download it here](/download/). New servos all come set to the same bus ID, so first [give one of yours another ID](/guide/03d-diy-reference-stand/#giving-each-servo-its-own-bus-id). Then [A Motorised Stand](/guide/03c-motorised-stand/) in the user guide shows you how to connect the stand and set it up.
