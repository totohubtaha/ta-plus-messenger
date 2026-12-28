# TA PLUS

An unofficial messaging app for iPhone that uses the Telegram API. It is not made or endorsed by Telegram or Swiftgram.

It is built from [Swiftgram](https://github.com/Swiftgram/Telegram-iOS), a fork of
[Telegram for iOS](https://github.com/TelegramMessenger/Telegram-iOS), at the commit in `UPSTREAM_COMMIT`, with the
changes in `patches/`. Those projects' licences and credits apply to the result.

## What the patch adds

- Ghost mode, with separate switches: read receipts, typing, online status, stories.
- Call recording for one-to-one calls, started by hand from the call screen, with a list of the recordings.
- The app opens when a sideloading tool removes its app group.
- The name, logo, colours and store page of TA PLUS (taplus.app).

## Build

1. Get an `api_id` and `api_hash` at https://my.telegram.org (API development tools).
2. In this repository: Settings, Secrets and variables, Actions, New repository secret. Add `TELEGRAM_API_ID` and
   `TELEGRAM_API_HASH`. Never put them in a file here.
3. Actions, Build TA PLUS, Run workflow. The first build takes hours; if it runs out of time, run it again and it goes
   on from the saved cache.
4. Download `TA-PLUS.ipa` from the run and sign it with Sideloadly or AltStore.
