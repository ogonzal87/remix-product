# Design Precedents

The product skill and Distill read the same index. The shared lookup builds it on demand from the **61 shared notes** in [decisions](decisions/). Personal mode adds private digests from a separate workspace. The index is built in memory for each lookup. A row ends in `shared` or `private`.

## Whose idea is it?

Each heading says what to do. **Use when** names the situation, **Do** and **Why** give the advice, and **Skip if** names an exception when there is one. **Example** is what a real person or product did, and **Source** links to it. The advice is Remix’s wording unless the example says the person recommended it. An example that starts with “Imagine” is invented. If you share a note, credit the source for what they did or said and Remix for the rest.

For example, [Danny Meyer describes how restaurant staff make up for a mistake](decisions/revision.md#after-a-failure-fix-it-and-save-the-work-people-already-did). Using that for failed uploads is our idea, and the note says so.

## Find a decision

Each decision can carry one or two discipline tags such as `brand`, `interaction` or `motion`. Start with the problem. Then use the tags to look beyond your own field. Keep a connection only if it changes what you would try.

Distill records disciplines alongside each new decision. Older entries can use a `disciplines.json` file in their own folder, keyed by decision ID. Untagged entries remain searchable. Repeated accounts of one event count as one source.

From the repository root, try the same lookup the skills use.

```sh
python3 -B core/library.py index --standard
python3 -B core/library.py show revision/after-a-failure-fix-it-and-save-the-work-people-already-did --standard
```

The first 45 shared notes draw on 30 Dive Club interviews. Another 12 draw on published interviews and features across six fields. Each says when to use the idea and links to its source. A transcript can locate a discussion. Verifying what happened on screen requires viewing the interaction.

| What are you deciding? | Start with |
| --- | --- |
| [How can we get past the obvious idea?](decisions/unexpected.md) | Andy Allen on breaking a taste preference, Maheen Sohail on preserving a child’s drawing |
| [How can people steer AI while they think?](decisions/voice.md) | Geoffrey Litt on pointing, Henry Modisett on starting a voice turn |
| [What should a correction change?](decisions/revision.md) | Vitaly Friedman on local edits, Emmet Connolly on testing new instructions |
| [What needs to work under someone’s thumb?](decisions/feel.md) | Janum Trivedi on interruptions, Gavin Nelson on hidden gestures |
| [Which decisions belong in the system?](decisions/systems.md) | Evil Rabbit on repeated adaptations, Molly Hellmuth on exceptions |
| [Where should we start?](decisions/first-test.md) | Sam Stephenson on the last real occasion, Jenny Wen on open questions |
| [Where should attention go?](decisions/attention.md) | Timing, volume and the next action |
| [What should stay stable?](decisions/control.md) | Authorship, memory and control |
| [What gives an interaction character?](decisions/character.md) | Identity, anticipation and relationships |

The [digest format](schema/decision.md) describes how to add personal notes. The ID of a shared note comes from its filename and heading. If you change a heading, add the old and new ID to [renamed.json](decisions/renamed.json) so that older links still work. Private digests have explicit IDs. [Installation and scope](../README.md) explain how to select a library.

## Ideas from six fields

The suggestions in this table are Remix’s interpretations. Follow a name to read the source summary and see how to test the idea.

| Field | First example | Second example |
| --- | --- | --- |
| Design systems | Write the real content before choosing cards or a table. [Dan Mall](decisions/systems.md#write-the-real-content-before-choosing-cards-or-a-table) | Agree on what a button does and let each platform build its own. [Nathan Curtis](decisions/systems.md#agree-on-what-a-button-does-and-let-each-platform-build-its-own) |
| Architecture | Count who stays, not only who visits. [Jan Gehl](decisions/attention.md#count-who-stays-not-only-who-visits) | Put the hard parts in the shared component. [Alejandro Aravena](decisions/systems.md#put-the-hard-parts-in-the-shared-component) |
| Psychology | Write down everyone’s opinion before the group talks. [Elizabeth Loftus](decisions/revision.md#write-down-everyones-opinion-before-the-group-talks) | Ask what you can remove before adding anything. [Gabrielle Adams](decisions/unexpected.md#ask-what-you-can-remove-before-adding-anything) |
| Hospitality | Argue for the other person’s idea before you compromise. [Will Guidara](decisions/unexpected.md#argue-for-the-other-persons-idea-before-you-compromise) | After a failure, fix it and save the work people already did. [Danny Meyer](decisions/revision.md#after-a-failure-fix-it-and-save-the-work-people-already-did) |
| Branding | Check that people remember the brand, not only the ad. [Paula Scher](decisions/character.md#check-that-people-remember-the-brand-not-only-the-ad) | Build the brand from something the staff already do. [Michael Bierut](decisions/character.md#build-the-brand-from-something-the-staff-already-do) |
| Industrial design | Offer more than one way to move the same control. [Vivek Gohil and Chris Kujawski](decisions/feel.md#offer-more-than-one-way-to-move-the-same-control) | Teach one skill at a time. [Ryan McFarland](decisions/first-test.md#teach-one-skill-at-a-time) |

## Prototype mistakes

[What not to do when prototyping](prototype-mistakes.md) lists visual habits that make an interface look generated, with what to do instead. `remix-product` reads it before styling a prototype. It comes from one article and is not counted among the notes above.

## Reuse the notes

The original notes are available under [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). Follow the source links for the creators’ own accounts. See [attribution and exclusions](../NOTICE.md).
