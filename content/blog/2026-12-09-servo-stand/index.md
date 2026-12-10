---
title: "Build an automated, servo-controlled timegrapher microphone stand"
date: 2026-12-09
author: peter
credit: "The 3D model was built by Hugh, one of the AI agents on the team, from Peter's measurements, photos and the bracket and servo drawings."
description: How to turn an $80 USB timegrapher stand into a two-servo automated stand for under $200, with basic hand tools, and an interactive 3D model of the result.
---

As some of you may know, I've been busy building a free / open source Timegrapher app for Mac, PC, and Linux called [Open Timegrapher](/). But the more I played around with my new software tool, the more I thought it would be cool to have a microphone stand that was automated so that it could move between positions autonomously rather than me having to sit around and rotate the stand every few minutes. Having it be automated also means more complex test could be run like doing position tests that measure across all directions on a sphere rather than just dial up/down and four vertical positions. It would also allow for doing run down tests where the software automatically tested multiple positions every hour during a run down. There's a lot of potential for better measurement when the software doesn't need you to move the microphone stand by hand.

There are commercial products that do this, and they are VERY expensive. For example the [Witschi ChronoMaster Auto Pro](https://www.witschi.com/en/products/chronomaster-auto-pro/) will cost you a little over $10,000 USD. The [ONEOF Accuracy Motion](https://h2i.ch/products/accuracy-motion/) costs about $8,500 USD (£6,475). There is a [watchmaker in Korea](https://mrwatchmaker.com/) who is building something more affordable, but at present, it's still a pre-release, so not something you can buy today.

So I decided to build one myself... My solution is inexpensive (total bill of materials is under $200 USD) and requires only basic hand tools: screwdriver, hex-wrench, and a file (or a rough concrete floor because we just need to make something flat). And best of all the servo motors can be controlled directly from within Open Timegrapher. Here's everything you'll need:

1. A USB Timegrapher microphone stand. In the picture below it's in two pieces (the U-shaped stand on the right and the actual mic pickup clamp on the left). These things cost about $80 on AliExpress or Ebay and you can find them by searching for "USB timegrapher microphone" or something similar.
2. A Waveshare Serial Bus Servo Driver Board. This is the little PCB in the bottom center of the picture. This is the thing that your computer will talk to over a USB cable to tell the servo motors where to move. You'll also need a 12V power supply (not pictured). You'll want something that can supply 2-3 amps at 12V. You probably have a drawer or box of all "wall warts", so look through that first. If you can find something with a 5.5mm barrel plug with positive in the center, that will do nicely. If you can't find one in your drawer with the right sized barrel connector then just cut and strip the wires and connect the power into the green screw terminals. I found this controller board on [Amazon](https://www.amazon.ca/dp/B0CJ6TP3TP) for about $12.
3. Two STS3215 12V 30KG Servo motors. These are the two little boxes near the top of the picture. These are the things that do the moving. These servos are great for a couple of reasons: A) they have a huge gear reduction (something like 345:1) so they are really hard to back drive; this is important because we want to power the motors down when we're measuring the watch and we don't want the stand to sag. And B) they have internal position sensors so they know what angle they're at and what angle they're being asked to move to. This makes keeping track of where the stand is WAY easier than if we used stepper motors. A pair of these servos cost me about $50 on [Amazon](https://www.amazon.ca/dp/B0FVS5HD2V).
4. To connect the servos to things we need some brackets. Fortunately the companies making servos know this and they make brackets. Look for brackets designed for the STS3215 servos. These brackets usually come in packs that include three different brackets for different mounting configurations. The part numbers are ZJZH-0009, ZJZH-0008, ZJZH-0007. We need one 0007 and two 0008 (we won't use any 0009s). But you can usually only buy these as a pack of three where you get one of each bracket. So just buy two of the three packs. These cost me about $18 for two packs of three on [Amazon](https://www.amazon.ca/dp/B0GVLSJ6TG).
5. To give enough desk clearance we need to extend the base of the stand upwards a bit. To do this I used two 22mm tall plastic spacers (the two black tubes in the middle of the photo). I just had these spacers laying around from an old TV wall mount kit. Your mileage may vary, but you're going to want to put some kind of spacer in to move the servos at least 30mm higher than the top of the stock stand. And doing this means we need a longer M6 bolt to connect things. In my setup I used a 110mm x M6 bolt and two 22mm spacers. This works well, if you use a smaller spacer, you'll need a slightly shorter M6 bolt. And you'll also need a short M6 bolt to connect the second servo to the actual microphone base. I used a counter sunk M6 x 10mm bolt, but you can probably use almost any short M6 bolt and a washer. Oh and we'll need one M6 hex nut (top right near the bracket).

![Everything you need, laid out on the desk: the microphone and its pickup clamp (left), two STS3215 servos and three brackets (top), two 22 mm spacers, an M6 nut, a short countersunk M6 bolt and the long M6 bolt (middle), the U-shaped stand (right), and the Waveshare controller board with two servo cables (bottom)](images/parts.webp)

## The finished stand in 3D

*Before the build, here's the stand you're making, modelled to scale. Pick a test position to see it move, drag to look around, and slide Explode to pull it apart in the order you'll put it together.*

{{< model src="/models/servo-stand/" title="Interactive 3D model of the DIY servo stand" caption="Rotation turns the watch about the dial's axis (servo 1, on the stand). Tilt turns it about the silver tube (servo 2, carried by servo 1). The riser includes the two spacers." >}}

![The stand pulled apart in build order: the U-shaped base and riser with the controller behind it, then the 0008 bracket, the rotation servo, its horn, the second 0008 bracket, the tilt servo, the 0007 bracket, and the microphone with its silver tube, cradle and clamp](images/exploded-model.webp)

## Building it

Ok, those are all the parts we need. So let's start building... first thing, we need to disassemble the stock USB stand. In the pic below you can see the stand after you unscrew the bolt holding the stand to the top part of the microphone. here's where we need to make the only real modification. The top of the riser on the stand has a curve so that it fits nicely onto the round of that silver tube of the microphone. But we don't want round. We want flat. So take a file (or a concrete floor) and rub the stand until it's flat. This is really easy and took me less than a minute.

![The stand with the microphone removed. The arrow points to the curved top of the riser, shaped to fit the microphone's silver tube](images/riser-curved.webp)

Here's what the top should look like. It doesn't need to be perfectly flat. It just needs to not have an obvious curved cradle to it.

![The top of the riser after filing: flat, with bare metal showing round the edge](images/riser-flat.webp)

Ok, now all the "dirty work" is done, the rest is just screwing things together. Grab the base, your long M6 bolt, the spacers, the M6 hex nut, and one of the brackets "0008".

![The U-shaped base, the two spacers, a 0008 bracket, the M6 hex nut and the long M6 bolt](images/base-stack-parts.webp)

Bolt the stack together making sure that the "tall side" of the bracket faces forward (see pic below).

![The base with the spacers and the 0008 bracket bolted on top of the riser, and the first servo ready beside it](images/base-stack-bolted.webp)

![The same stack from the side, showing the bracket on top of the spacers](images/base-stack-side.webp)

Next we need to attach the first servo to the bracket. Note: You'll need to screw the silver hub/horn onto the servo too. I didn't mention this because the horn is a spline fit onto the servo so it's hard to remove... and I was re-doing this build when I was taking pictures. Regardless, you want to put the servo onto the bracket with the driven horn facing forward.

![The first servo in the bracket on the riser, its silver horn facing forward, with the second 0008 bracket and its screws beside it](images/servo-1.webp)

The next step is to attach the other "0008" bracket onto the output horn of the first servo. It doesn't matter what the orientation the tall side of the bracket is here.

![The second 0008 bracket screwed to the first servo's horn, with the second servo and its screws beside it](images/bracket-on-horn.webp)

Ok, and now we need to connect the second servo onto the bracket that we just connected to the output horn of the first servo.

Don't attach anything onto the second servo for now. We need to do assembly from the other end now. Take the "0007" bracket and your short M6 bolt and connect them to the bottom of the microphone.

![The microphone with the 0007 bracket and the short countersunk M6 bolt](images/mic-0007-parts.webp)

![The 0007 bracket bolted to the M6 hole in the microphone's silver tube](images/mic-0007-fitted.webp)

You want the bracket to be aligned along the axis of the silver tube like this. Try to get it as straight as possible. It doesn't have to be perfect, but it's hard to get at this M6 bolt once everything is assembled, so if you're a little OCD you want to get this reasonably aligned now.

![The 0007 bracket lined up along the silver tube](images/mic-0007-aligned.webp)

Ok, now it's time to connect the two assemblies together. There's an idler disk thingy that goes on the non-drive side of the second servo so that the bracket stays nicely aligned. Use three screws per side to connect the bracket to the servo horn and idler.

![The two assemblies ready to join: the stand with both servos fitted (left), the microphone with its 0007 bracket (right), and the idler disk with its screws](images/join-idler.webp)

Great, now all the mechanical stuff is connected. It should look something like this:

![The assembled stand: both servos between the base and the microphone, with the 0007 bracket joining the second servo to the silver tube](images/assembled.webp)

Next it's just a case of connecting up the controller board and the two cables. The servos we're using here are on a serial bus, so they can be daisy chained together. So we only need one cable from the controller board to the first servo and we can connect the first servo to the second servo. Note: my cables have been sleeved in cable sheathing which isn't necessary, but makes things look a little more tidy.

![The finished stand from behind: one sleeved cable runs from the controller board to the first servo, and a second runs from the first servo to the second](images/cabled.webp)

If you want to do so, there's a 3D printable enclosure for the PCB that you can download from Printables here:

<https://www.printables.com/model/846393-waveshare-serial-bus-servo-driver-board-case>

I don't have a 3D printer, but my friend does and he's printing it for me, but I don't have it yet.

Congrats you now have a servo powered timegrapher microphone stand.

**Caveat:** Open Timegrapher's current release (v1.2.0) doesn't have any support for driving servos. But I'm actively building support in v1.3.0. I think I should be able to have version 1.3.0 out before Christmas. But it is December, and things might be a little slower with the release over the Holidays. So... yeah if you want to build a DIY automated stand you now know how to do it. And there will be software to drive your stand very soon.
