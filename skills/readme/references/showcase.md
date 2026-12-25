# Pictures and clip

Make them with a script that stays in the project, so that the next update can make them again.

## Files

Put everything in `docs/showcase/`, or where the project already keeps such files:

- `<screen>-light.png` and `<screen>-dark.png`: 1200 × 760, at 2x
- `<flow>.gif`: 390 px wide
- `record.mjs`: the script
- `README.md`: only when there is sample content by other people. Write its source, author, and license.

## Make them

1. Copy [assets/record.mjs](../assets/record.mjs) into the folder. Set `SCREEN` and `FLOW`, and fill in `prepare` and `play`. Leave the rest as it is.
2. Use sample content that looks real. Never use real user data, keys, or private photos. Use photos only with a license that allows it, such as CC0, and remove location data.
3. Record the local build of the code that the README describes.
4. If the project already has Playwright, use it. If not, install `playwright` with the project's own package manager, without a change to its package files (`npm install --no-save playwright` in an npm project or one with no packages), then run `npx playwright install chromium`.
5. Run `node docs/showcase/record.mjs <address>`. It needs `ffmpeg`.
6. Open every file and look at it. Take a few frames from the clip and check that the text is readable, the finger is on the right button, and each step can be seen.

## A good clip

- Show the main task from start to result. Something must change in the first 2 seconds. Do not start with a title or a loading screen.
- Stop for 1 to 2 seconds after each result, so that people can read it.
- End on a screen like the first one, so that the loop has no hard jump.
- Aim for 10 to 15 seconds and less than 3 MB. If it is larger, cut steps first.
- Close first-use tips and messages before you record.

## Why the script stops the clock

The page's clock stands still between two pictures, so a slow computer makes the same smooth clip. Playwright's fake clock does not move CSS or `element.animate()` animations, so the script moves them by hand.

This does not work for video, for WebGL that reads the real time, or for an app that waits for a server or a worker. For those, record the live page with `Page.startScreencast` from the Chrome DevTools Protocol and give each frame its own duration in ffmpeg's `concat` list.

## Put them in the README

```html
<a href="https://app.example.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/showcase/editor-dark.png">
    <img src="docs/showcase/editor-light.png" alt="What the picture shows.">
  </picture>
</a>

<p align="center">
  <img src="docs/showcase/flow.gif" width="300" alt="On a phone: the first step, the second step, and the result.">
</p>
```

Use a GIF for the clip. GitHub does not play an MP4 file that is in the repo.

If the app has no dark mode, use one picture and no `<picture>` tag.
