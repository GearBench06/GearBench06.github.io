title: Bambu Lab AMS 2 Pro Maintenance: Drying Settings, PTFE Tubes, Desiccant and the Spares Worth Keeping
category: 3d-printing
order: 34
description: A research guide to keeping a Bambu Lab AMS 2 Pro running: Bambu's drying temperatures and times, when to swap PTFE tubes and desiccant, tube sizes for the X2D, and the cheap spares on Amazon, with prices checked Jan 1, 2027.
date: 2027-01-01
updated: 2027-01-01
---
I print on a Bambu Lab X2D with an AMS 2 Pro sitting on top of it. The AMS 2 Pro has been great. It makes multicolor prints possible, and it works great. You can read more in my [X2D and AMS 2 Pro review](../bambu-lab-x2d-and-ams-2-pro/).

I print almost every day and mostly run Bambu Lab filament, so the AMS gets worked hard. One thing I did was print a riser for the X2D that keeps the PTFE tubes from rubbing against the top glass, so the tubes don't wear out. That's the whole reason this post exists: the tubes and the stuff around them are the parts that wear.

**Read this first:** everything below my intro is research, not something I measured. The maintenance steps and numbers come from Bambu Lab's [AMS 2 Pro maintenance page](https://wiki.bambulab.com/en/ams-2-pro/maintenance/basic-maintenance), its [filament drying guide](https://wiki.bambulab.com/en/filament-acc/filament/dry-filament), its [filament tube reference](https://wiki.bambulab.com/en/filament-acc/acc/ptfe-tube) and the [AMS 2 Pro store page](https://us.store.bambulab.com/products/ams-2-pro). Buyer feedback comes from Amazon's review summaries on each listing. Prices and Amazon ratings are what we saw on **Jan 1, 2027** and will move.

## Quick list

| Item | Why | Price seen | Amazon rating |
|---|---|---|---|
| [Sovol PTFE tube, 2.5 mm ID x 4 mm OD, 5 m](amz:B0FFB6MQTB) | Spare tube for the AMS-to-printer run, comes with a cutter and 2 couplers | $7.99 | 4.7 (7,910 ratings) |
| [Allen Tech PTFE tube cutter](amz:B0756D2T73) | Square cuts so tubes seat properly | $7.99 | 4.6 (1,149 ratings) |
| [Dry & Dry orange indicating silica gel, 2 lb](amz:B01I5Y2DG6) | Rechargeable desiccant beads | $17.99 | 4.8 (8,578 ratings) |
| [Wefuit AMS desiccant packs, 5-pack](amz:B0D8VMLFSS) | Disposable calcium chloride packs | $15.51 | 4.3 (40 ratings) |
| [Bambu Lab AMS 2 Pro](amz:B0F6397NCM) | If you're adding a second unit | $245.00 | 4.4 (80 ratings) |

All of those listings showed in stock on Jan 1, 2027. Bambu's own US store had the AMS 2 Pro at $229 (typical price $299) the same day, so check there before buying it on Amazon.

## The maintenance routine, in Bambu's words

Bambu's AMS 2 Pro page lists five things to keep an eye on: the PTFE tubes, the tube couplers, the feeding funnel, the support shaft and the desiccant. Here's the short version.

- **Keep filament dry.** Bambu says wet filament gets brittle and causes feeding errors. More on drying below.
- **Use approved filament.** Bambu's spec list says the AMS 2 Pro doesn't support filament with carbon fiber or glass fiber, or its own PET-CF and TPU 95A. Its maintenance page warns that flexible TPU can stretch and jam in the feed path.
- **Clean out dust and filament bits** around the feeders, couplers and support shaft with a soft brush or compressed air during each maintenance round.
- **Check the couplers** at every spool change for looseness, cracks or wear, and replace a bad one.
- **Look at the feeding funnel** for grooves or shavings. Bambu says the AMS 2 Pro's ceramic funnels hold up better than earlier designs.
- **Grease the feeder gears.** Bambu says to pick up a little lubricant grease on a short piece of filament and spread it on the gears of the loading and unloading assembly.
- **Keep firmware current** on both the AMS and the printer. Bambu says updates improve drying and feeding logic.

## PTFE tubes: the part that actually wears out

Bambu calls PTFE tubes consumables. Filament rubs them every time it loads and unloads, and a worn tube leads to feeding failures and jams. Bambu's AMS 2 Pro page says to replace them when you get feeding errors, feel drag while loading, or after heavy use, especially with abrasive filament. Its older first-gen AMS page gives a harder number: every two months in normal use, and monthly with abrasive filament like carbon fiber or glow-in-the-dark.

When you replace one, Bambu says to cut it cleanly with no fraying, seat it all the way into the coupler and route it without sharp bends. That's why a real tube cutter is worth $8. A crooked cut from a utility knife is what people usually blame for a tube that won't seat.

### Tube sizes for the X2D and AMS 2 Pro

From Bambu's filament tube reference:

| Tube | Length | ID / OD |
|---|---|---|
| AMS → filament buffer (X2D) | 525 mm | 2.5 / 4.0 mm |
| External spool holder → buffer (X2D) | 355 mm | 2.5 / 4.0 mm |
| Inside the AMS 2 Pro (4 tubes) | 185 mm x 2 + 225 mm x 2 | 2.5 / 4.0 mm |
| X2D auxiliary extruder → auxiliary hotend | 525 mm | 2.0 / 4.0 mm recommended (2.5 / 4.0 acceptable) |

One catch: Bambu's separate AMS 2 Pro tube replacement page lists the internal tubes as 2.0 / 4.0 mm, which doesn't match its main reference table. If you want zero guesswork on the short internal tubes, buy Bambu's own AMS 2 Pro tube set from its store. For the longer 2.5 mm runs, generic tube works.

The [Sovol 5 m kit](amz:B0FFB6MQTB) is 2.5 mm ID x 4 mm OD and comes with a cutter and two couplers for $7.99. Five meters covers the X2D's AMS-to-buffer run many times over. Amazon's review summary says buyers find it smooth and good quality, and one buyer says it worked on their AMS 2 Pro with no feeding issues. On the other side, some report the cutter didn't give a straight cut or was missing a blade, and jamming reports are split. Some buyers say the tube slipped in certain fittings.

If the kit's cutter disappoints, the [Allen Tech cutter](amz:B0756D2T73) is a standalone option at $7.99. Buyers mostly say it cuts clean and square. The complaints are rust (it isn't stainless), a few dull or chipped blades, and some cuts that come out slanted.

## Desiccant: check it, don't forget it

The AMS 2 Pro dries filament with heat, but Bambu still says to put desiccant in it. Desiccant goes between the feeder assemblies or at the filament outlet. Bambu's maintenance page says to replace it when the color indicator shows it's saturated, or after roughly four to six weeks of continuous use. Its desiccant status page says to check it every two weeks. Take new packs out of their sealed plastic bag before they go in.

Two ways to go:

- **Rechargeable beads.** [Dry & Dry orange indicating silica gel](amz:B01I5Y2DG6) is $17.99 for 2 lb. The seller says the beads turn dark green at 50 to 60% absorbed and can be recharged in an oven at 200 to 250 °F or in a microwave on defrost. You need a breathable bag to hold them. Buyers say it keeps their AMS dry and recharges easily, and several mention using it in Bambu printers for months. The split is on the color change: some say it's easy to read, others say it never changed or turned the wrong color.
- **Disposable packs.** The [Wefuit 5-pack](amz:B0D8VMLFSS) is calcium chloride in 24 g pouches, $15.51, and lists the AMS 2 Pro as compatible. The seller says they're single use, not rechargeable, and to take them out before heated drying unless you've confirmed they can handle the temperature. That matters on an AMS 2 Pro, since it heats. Fewer reviews here (40 ratings, 4.3 average).

## Drying settings Bambu publishes for the AMS 2 Pro

The AMS 2 Pro tops out at 65 °C, and Bambu says it only hits that when the room is at least 25 °C (77 °F). In a cold garage or shop, it may not get there, and Bambu says that isn't a fault.

From Bambu's drying parameter table (AMS 2 Pro column):

| Bambu filament | Dry before use? | AMS 2 Pro setting |
|---|---|---|
| PLA Basic / PLA Matte | Recommended | 45 °C, 12 h |
| PLA Silk+, PLA-CF/GF, PLA Aero, PLA Galaxy | Recommended | 45 °C, 12 h |
| PLA Wood | Required | 45 °C, 12 h |
| Support for PLA, Support for PLA/PETG | Recommended | 60 °C, 12 h |
| PETG, PETG-CF | Recommended | 65 °C, 8 h |
| ABS, ASA | Recommended | 65 °C, 12 h (Bambu flags it may not fully dry) |
| TPU 85A/90A/95A HF, TPU for AMS | Required | 65 °C, 12 h (Bambu flags it may not fully dry) |

A few rules from Bambu's guides:

- **Pull PLA and TPU out before a PETG or ABS cycle.** Those temperatures are past PLA's softening point, and Bambu says the spools may deform. Drying at the PLA setting is fine with other filament left in.
- **Use rotating drying when you can.** Pull the filament end out of the feeder, tuck it on the spool and tick "Rotate spool while drying." Bambu says the spool turns 30° every 5 minutes for more even heat. Bambu says static drying isn't suitable for PLA, PVA, Support for PLA/PETG or TPU.
- **The X2D can power one AMS 2 Pro's drying by itself.** Bambu says that while one AMS 2 Pro dries without its own adapter, the X2D won't heat the bed or hotend, move, or load filament, because power goes to the AMS first. Each extra AMS 2 Pro needs its own 24V 4A adapter, and Bambu says to use its official one.
- **After drying,** let the spool cool 5 to 10 minutes, then store it sealed with good desiccant.

For ABS and ASA, Bambu points to the AMS HT, the printer's heated bed or a [filament dryer](../best-filament-dryers/) if you want them fully dry. More on those materials in [ABS and ASA filament for the X2D](../best-abs-asa-engineering-filament-bambu-x2d/).

## Spool sizes

Bambu's store lists the AMS 2 Pro spool limits as 50 to 68 mm wide and 197 to 202 mm in diameter, for 1.75 mm filament. That fits most 1 kg spools. Bigger 2 to 3 kg spools won't fit, so those need an external spool holder or a separate [storage box](../best-filament-storage-boxes-vacuum-bags/).

## When the light turns red

Bambu's LED guide for the AMS 2 Pro: a steady white light means it's working normally. A feeder flashing red usually means it didn't detect filament after the print started, and loading filament clears it. A steady red light means the feeder doesn't see filament but the internal hub does, which can mean filament snapped inside the hub.

For snapped filament, Bambu says wet filament is the usual cause, and the first thing to try is disconnecting the white PTFE tubes and pulling the broken piece out. The AMS 2 Pro has tool-free access to its tubes from the top, according to Bambu's store page.

## What I'd keep on the shelf

Going by Bambu's guides, not by testing every item:

1. A roll of 2.5 mm PTFE tube and a cutter (about $8 for the Sovol kit).
2. Desiccant, either rechargeable beads or disposable packs (about $16 to $18).
3. Bambu's own internal tube set if your AMS 2 Pro has been running a long time.
4. A spare coupler or two. The Sovol kit includes two.

That's roughly $25 of parts to head off most feeding problems. If you're still setting up your printer, see [Bambu printer accessories worth buying](../best-bambu-printer-accessories/) and [X2D nozzles, hotends and build plates](../bambu-lab-x2d-nozzle-hotend-build-plate-guide/).

[Check the AMS 2 Pro on Amazon](amz:B0F6397NCM)

For general maintenance and finishing tools, see [best 3D printer tool kits](../best-3d-printer-tool-kits/).
