# Cover and title choices

For each new video cut, create two real cover images and titles. Keep the final film, audio, captions, and source facts fixed. For a cover-only revision, preserve the previous files privately. Never publish to run a test without authorization.

## Design two ways into the same story

1. Find the strongest demonstrable action and the decision that follows it. Write the exact frame time for each in the final export. Confirm both stills visually. Keep a hypothetical consequence clearly hypothetical.
2. Make A about the action. Start with the creator's approved look or a strong real frame of the subject. Give one visual element priority. For example, show a snapping hand with “SNAP. SENT.” and pair it with “Can a Finger Snap Send an Email?”
3. Make B about the stakes. Change the visual idea and composition. A letter with “Refund by Friday?” circled can support “Would You Let AI Promise a Refund in Your Name?” A color swap gives little information. Use source evidence for factual claims. Treat generated art as illustration and disclose where applicable.
4. Use the creator's design language. A few large words, clear contrast and a single focal point usually work best. Make the title add context beyond the cover. Leave room for platform overlays. Check spelling, face, gesture, truthfulness and legibility at phone size, in grid crops and full size. Redesign a weak crop. Prepare separate portrait and landscape compositions when needed.
5. Export both covers as real JPG or PNG files in the destination's aspect ratio. Name the suggested image Cover.jpg at packet root and keep both options in variants/. Save the lead's public title in title.txt or the preferred first line in post.txt. Keep all attribution and disclosures in both alternatives. Include both options in the delivery archive.

## Choose the right comparison

Check current official guidance, account eligibility and the actual composer. Recheck [YouTube thumbnail uploads](https://support.google.com/youtube/answer/72431), [YouTube test eligibility](https://support.google.com/youtube/answer/16391400), [Facebook Reels tests](https://about.fb.com/news/2023/11/helping-creators-test-content-and-earn-rewards/) and [TikTok cover selection](https://support.tiktok.com/en/using-tiktok/creating-videos/editing-posting-and-deleting). Record the date and links privately.

- As checked on 2026-12-16, YouTube describes custom portrait Shorts uploads for eligible channels. Native YouTube A/B tests exclude Shorts. For a frame picker, give seconds from the exact video and let the creator preview the frame. Never insert a cover into an approved film by default.
- For Instagram, Facebook and TikTok captions, supply alternative first lines when the composer has no title. On Bilibili provide titles and separate topic tags in the requested language. X and LinkedIn text posts get two complete readable alternatives. Skip artwork for a text-only assignment.
- Label a recommended lead as editorial. Explain the reason and specify what could overturn it. A simultaneous title and cover change tests a package. To attribute effects, vary one element at a time. Keep the audience, clip, body and attribution fixed. Use a native split test only when supported. Otherwise use private comparisons or report observational results with limitations.
- Before testing, record the metric, denominator, observation window and decision rule in review/. For a private test, alternate presentation order and check that viewers can identify the promise at a glance. Separate their answers from measured platform results. Never invent a winner. Save outcomes or an inconclusive result with the project feedback.

## Studio contract

Add a variants object to the existing private release.json without overwriting policy or upload notes. Use the exact relative paths within that packet and frame times in seconds. A and B are choices for a single release. A different video cut gets its own packet.

```json
{
  "variants": {
    "field": "title",
    "lead": "A",
    "note": "A shows the gesture immediately. Choose a cover manually for this Short.",
    "A": {"text": "Can a Finger Snap Send an Email?", "image": "variants/Cover-A.jpg", "alt": "A snapping hand beside a paper plane", "frame": 1.2},
    "B": {"text": "Would You Let AI Promise a Refund in Your Name?", "image": "variants/Cover-B.jpg", "alt": "Friday circled on a refund letter", "frame": 32.6}
  }
}
```

Use field `hook` to change just the first line of post.txt. The dashboard copies the full post with that opening. Each opening must work with the unchanged body and fit the platform's limit. For text packets omit image, frame and alt. Use frame only for video. Check each option in Platforms and compare clipboard text with the intended public fields. Run `python scripts/delivery.py check PROJECT --policy --variants`. This checks presence and basic consistency. It cannot judge visual quality or establish that a platform test ran.
