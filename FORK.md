# What this fork adds

The branch `delta-bundles` is the official plugin
([kastro5/opendeck-ulanzi-d200](https://github.com/kastro5/opendeck-ulanzi-d200),
currently 1.5.0, same version number) plus two things SvenDeck needs. They are
kept in this one file and in `d200x_plugin.py`, so the official docs stay as
they are and updates merge easily. Installing an official release removes them.

**Pictures from other programs.** OpenDeck gives a plugin no way to show
something on the wide screen for a moment (a dial's own picture never reaches
the deck), so the plugin watches a file instead. Write a PNG to
`%TEMP%\d200x-wide-overlay.png` (Windows) or `$TMPDIR/d200x-wide-overlay.png`
(Linux, usually `/tmp`), or to the path in `D200X_OVERLAY_FILE`, and it's shown
on the wide screen for 2.5 s after the last write, then the clock comes back.
A square picture is centred over the background; one at least 1.5 times as wide
as tall fills the screen (draw it at 458×196, the panel's real size). Write to
a temporary name and rename it, so a half-written file is never read. Another
plugin can use this to show a dial's value while it's turned, or a short list.

**Idle time.** Every key press and dial event touches
`%TEMP%\d200x-last-input` (or `D200X_ACTIVITY_FILE`), so other programs can
tell how long the deck has been left alone, for example to switch back to the
main page.
