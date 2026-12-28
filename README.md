# TA PLUS

An unofficial messaging app for iPhone that uses the Telegram API. It is not made or endorsed by Telegram or Swiftgram.

It is built from [Swiftgram](https://github.com/Swiftgram/Telegram-iOS), a fork of
[Telegram for iOS](https://github.com/TelegramMessenger/Telegram-iOS), at the commit in `UPSTREAM_COMMIT`, with the
changes in `patches/`. Those projects' licences and credits apply to the result.

## What the patch adds

- Ghost mode, with separate switches: read receipts, typing, online status, stories.
- Call recording for one-to-one calls, started by hand from the call screen, with a list of the recordings.
- The app opens when a sideloading tool removes its app group.
- Settings in sections, in Arabic or English, following the language chosen in the app.
- Saving stories to Photos, when their owner allows it.
- An Arabic font, when the build has its key.
- The name, logo, colours and store page of TA PLUS (taplus.app).

## Build

1. Get an `api_id` and `api_hash` at https://my.telegram.org (API development tools).
2. In this repository: Settings, Secrets and variables, Actions, New repository secret. Add `TELEGRAM_API_ID` and
   `TELEGRAM_API_HASH`, and `TA_IPA_PASSWORD`, a password of at least 12 characters that you choose. Never put them in
   a file here.
3. Actions, Build TA PLUS, Run workflow. The first build takes hours; if it runs out of time, run it again and it goes
   on from the saved cache.
4. Download the result from the run, open `TA-PLUS.zip` with the password (7-Zip, Keka or a similar app), and sign
   `TA-PLUS.ipa` with Sideloadly or AltStore.

## The Arabic font

The app can use thmanyah sans, (c) Thmanyah Publishing and Distribution. Its licence allows it inside a packaged app
and does not allow giving out the font file, so it is not in this repository. A build that has it encrypted at
`assets/arabic-font.enc`, with its key in the `TA_FONT_KEY` secret, includes it. Without it, the app uses the system's
Arabic font. Get the font itself from https://font.thmanyah.com.
