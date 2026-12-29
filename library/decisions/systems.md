# Which decisions should a system make for us?

These notes paraphrase published accounts. Timestamps refer to transcripts. We did not verify video playback.

## Make the most important choice easy to change in a generated page

**Use when:** a tool or AI builds a page from standard sections.

**Do:** let it assemble the common parts. Make the one choice that sets the page apart, such as the main image, easy to change without rebuilding the rest.

**Why:** a quick first draft saves nothing if you have to redo it to make it yours.

**Example:** Framer’s ready-made sections still needed a lot of customizing. Jorn van Dijk described an idea for a generator that would pick sections and draft the style, words and images. The interview gives no measured time savings.

**Source:** [Jorn van Dijk · 22:20–24:00](https://www.dive.club/deep-dives/jorn-van-dijk)

## Write rules for motion and contrast, not only for colors

**Use when:** people or AI build screens from your design system.

**Do:** add rules for how fast things move, how much contrast text needs and what happens when a panel closes. After a restyle, use the component as well as looking at it.

**Why:** two panels can look the same in a screenshot and behave differently.

**Example:** Pietro Schirano, talking about a design system used by the AI design tool MagicPath, said it needs guidance on motion timing and contrast. The rule about closing panels is our addition.

**Source:** [Pietro Schirano · 46:27–48:00](https://www.dive.club/deep-dives/pietro-schirano)

## Automate resizing only after the layout is settled

**Use when:** a team makes the same graphic in many sizes.

**Do:** design the widest and narrowest sizes by hand. If both work, let a tool make the sizes in between. Track how often someone has to fix its output.

**Why:** resizing by hand is slow, but automating an unsettled layout creates constant fixes.

**Skip if:** each size needs its own art direction.

**Example:** at Vercel, resizing slowed the team down. Once the billboard layout was settled, a tool adapted graphics to each placement. Designers then had to maintain the tool.

**Source:** [Evil Rabbit · 26:52–30:00](https://www.dive.club/deep-dives/evil-rabbit)

## If people keep overriding a setting, make it an option

**Use when:** designers keep changing the same detail of a shared component.

**Do:** count which detail they change back most often. Give that one its own setting.

**Why:** repeated overrides show that the default doesn’t fit real work.

**Skip if:** only one person asked. That isn’t enough for a permanent option.

**Example:** Molly Hellmuth advises small teams to keep a simple set of sizes named by use, and to add a separate setting for choices that keep coming back, such as icon size. Large teams have different needs.

**Source:** [Molly Hellmuth · 11:28–14:51](https://www.dive.club/deep-dives/molly-hellmuth)

## Use a longer headline if the short one leaves people guessing

**Use when:** you are choosing between a short, broad headline and a longer, specific one.

**Do:** show each to new visitors for a few seconds. Ask what they could do here. Pick the shortest one they get right.

**Why:** a few extra words cost less than a visitor who doesn’t know what you sell.

**Skip if:** your visitors already know the product.

**Example:** Katie Dill first liked a short Stripe headline. The team pointed out that it didn’t say what Stripe does, so they used a full sentence. It was a judgment call, not a test result.

**Source:** [Katie Dill · 05:00–06:00](https://www.dive.club/deep-dives/katie-dill)

## Write the real content before choosing cards or a table

**Use when:** you are deciding how to lay out information.

**Do:** put the real words on a plain page first. Then try the same content as cards, a table and a list. Include one very long item.

**Why:** the content shows what people need to compare. A layout that works with short labels can hide the item that matters.

**Example:** Dan Mall starts workshops by asking people to put the actual content in a browser. Then the team tries different components with it.

**Source:** [Dan Mall · Larry Swanson interview, plain text in a browser](https://ellessmedia.com/dpi/dan-mall/)

## Agree on what a button does and let each platform build its own

**Use when:** web and mobile teams need the same feature but can’t share code.

**Do:** write down what must happen, such as “one tap schedules it once, and both apps show it”. Let each team build its own button. Test both with a bad connection.

**Why:** people expect the same result on every device. The buttons themselves can look different.

**Example:** Nathan Curtis describes a team that would rebuild a button to avoid loading a whole stylesheet. A shared written specification lets separate versions stay consistent.

**Source:** [Nathan Curtis · SpoolCast, the cost of importing one button](https://archive.uie.com/brainsparks/2015/09/09/nathan-curtis-building-scalable-design-systems-and-style-guides/)

## Put the hard parts in the shared component

**Use when:** you are deciding what a design system component should handle.

**Do:** build in what teams usually get wrong, such as keyboard support in a dialog. Leave the easy parts, such as the wording, to them.

**Why:** teams can write their own text. Few will get accessibility right alone.

**Example:** architect Alejandro Aravena saw families enlarge small homes after moving in. With a small budget, the team built the parts families would struggle to build and left room for them to add the rest. Using this for components is our idea.

**Source:** [Alejandro Aravena · Alain Elkann interview, the housing subsidy and the frame](https://www.alainelkanninterviews.com/alejandro-aravena/)
