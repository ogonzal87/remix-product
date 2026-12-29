# What not to do when prototyping

Read this before styling a prototype, then check the finished screen against it. These are habits that make an interface look generated, collected in [an article by @yuwen_lu_](https://x.com/yuwen_lu_/article/2041187936738447565) from April 2026.

**Project rules win.** If the product’s design system or brand uses one of these on purpose, follow the product. The list is for choices nobody made.

**How sure is this?** It is one designer’s judgment, with no user testing behind it, and it will date. “Don’t” and “Do instead” paraphrase the article. “Fine when” is Remix’s addition. We read the text and did not inspect its images or video.

## Color and surfaces

| Don’t | Do instead | Fine when |
| --- | --- | --- |
| Put a colored icon in a box, card and border that are all shades of the same color. | Keep about 70% of the page in main neutrals, 20% in supporting colors and 10% in an accent. Drop borders where the backgrounds already separate things. | The tint carries a meaning, such as an error state. |
| Use frosted glass for cards, badges and buttons, especially over a gradient with a thin light border. | Use a solid surface. Check that text stays readable. | One layer floats over moving content and its text stays readable. |
| Put gradients on headline words and buttons. | Use one plain accent color. | The gradient shows data or belongs to the brand. |
| Put a shadow or glow behind a button on the page. | Give the button a solid fill with no extra border or shadow. | The element really floats, such as an open menu. |
| Add a colored left border to a card with rounded corners. | Remove the border. | The design system already defines this treatment. |

## Icons and type

| Don’t | Do instead | Fine when |
| --- | --- | --- |
| Fill every feature card with a simple icon in a small tinted square. | Drop the icon. Keep icons mostly for things people can press. | The icon helps someone tell items apart in a list they scan. |
| Use emojis as icons or illustrations. | Use one icon set, without boxes behind the icons. | People typed the emoji themselves, or it is a reaction. |
| Reach for a decorative serif headline to look elegant. | Use the product’s typeface. Choose a serif only for a reason you can state. | The brand already uses that serif. |

## Layout

| Don’t | Do instead | Fine when |
| --- | --- | --- |
| Put cards inside cards, or box a single line of text and its button. | Remove the inner container. Make secondary text quieter with size, weight or color. | The inner item can be moved, selected or opened on its own. |
| Add a round chat button in the corner that opens an AI popup. | Leave it out. Put help where the person gets stuck. | The brief asks for chat support. |

## Motion

| Don’t | Do instead | Fine when |
| --- | --- | --- |
| Lift a card on hover while its image also grows. | Use one small change, or none. | The movement explains what will happen next. |
| Fade every card in slowly as the page scrolls. | Show the content immediately. | It is a single entrance on a marketing page. |
| Leave content hidden until an animation runs. | Make content visible by default. Scroll quickly to the bottom and confirm that nothing is missing. | Never. Missing content is a bug. |

Emil Kowalski’s MIT-licensed skills go further on motion. See his [test for removing animations](https://github.com/emilkowalski/skills/blob/main/skills/improve-animations/REMOVE.md).

## Before you show it

Point at each decorative detail and say what it does for the person using the screen. Remove it if you have no answer. Avoid swapping one stock look for another. A plain gray page with one orange button can be just as unconsidered.
