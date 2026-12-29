# What needs to work under someone’s thumb?

These notes paraphrase published accounts. Timestamps refer to transcripts. We did not verify video playback.

## Let people close a panel while it is still opening

**Use when:** a panel, drawer or menu slides in and out.

**Do:** respond to a new tap or swipe right away, even halfway through the animation. Carry the current speed into the new direction. Check that keyboard focus follows too.

**Why:** people change their minds quickly. Waiting for an animation to finish feels like the product isn’t listening.

**Example:** Janum Trivedi shows a panel reversing while it opens. Keeping its speed avoids a sudden jerk.

**Source:** [Janum Trivedi · 25:37 and 30:11](https://www.dive.club/deep-dives/janum-trivedi)

## Give every swipe a visible button too

**Use when:** a gesture does something useful, such as swipe to dismiss.

**Do:** keep a visible button that does the same thing. Test the gesture early in a prototype that behaves like the real thing.

**Why:** many people never discover a hidden gesture.

**Skip if:** people keep triggering the gesture by accident. Then remove the gesture and keep the button.

**Example:** Gavin Nelson keeps a visible way to dismiss a screen because a swipe is easy to miss.

**Source:** [Gavin Nelson · 10:08 and 27:08](https://www.dive.club/deep-dives/gavin-nelson)

## Test how a gesture feels with pre-made images first

**Use when:** you want to try a new gesture that needs expensive graphics.

**Do:** make the frames ahead of time and play them as the finger moves. Try a slow drag and a sudden change of direction on a real device.

**Why:** you can judge the feel before anyone builds live graphics.

**Skip if:** the question is about speed or lag in the final product. Pre-made frames can hide that.

**Example:** Ryan Stephen made images of a turning crank in Blender, a 3D tool, and played them at different speeds in an app. Tuning was quick, though some frames were skipped near the end.

**Source:** [Ryan Stephen · 11:00–12:00](https://www.dive.club/deep-dives/ryan-stephen)

## Put the slow, emotional moment after sign-up, not before

**Use when:** you want an intro film or animation to set a mood.

**Do:** let people do one useful thing first, then show it. Add a Skip button.

**Why:** before sign-up, people haven’t decided to stay. A delay gives them a reason to leave.

**Example:** Retro showed a ten-second intro before sign-up. Rafa Conde recalled that fewer people started and that the gap was smaller by the end. The team did little follow-up, so treat the numbers as rough.

**Source:** [Rafa Conde · 10:00–12:00 and 19:00–20:00](https://www.dive.club/deep-dives/rafa-conde)

## Don’t show an animation that looks like a button

**Use when:** a sign-up page shows a moving preview of the product.

**Do:** make the preview work, or replace it with something still. Watch where people tap first.

**Why:** people tap what looks alive. If nothing happens, they get stuck.

**Example:** people tried to use the animations on Miro’s sign-up pages. Kate Syuma recalled that removing them helped, but gave no numbers and wondered whether a quieter preview would have worked too.

**Source:** [Kate Syuma · 22:00–24:00](https://www.dive.club/deep-dives/kate-syuma)

## Offer more than one way to move the same control

**Use when:** a control needs a precise movement, such as dragging a dial.

**Do:** let people also tap a step button or press an arrow key to reach the same value. Make sure each way can undo it too. Test with people who need the alternatives.

**Why:** not everyone can drag, but everyone needs the same result.

**Example:** Vivek Gohil plays driving games with the Xbox Adaptive Controller, accelerating with a knee button and steering with a hand switch. That is one player’s setup, so other people will need other inputs.

**Source:** [Vivek Gohil and Chris Kujawski · Microsoft Stories episode 3, the driving setup](https://ukstories.microsoft.com/features/microsoft-stories-podcast-episode-3-xbox-adaptive-controller/)
