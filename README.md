# The Router's Alibi

Entry for the make.fun bounty
[u-adzinsyariif-the-router-s-alibi-28df300e](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e):
one comedic line, in the WiFi router's own voice, explaining why it
dropped the connection at exactly the wrong moment.

The router gives its alibi like a suspect in a police procedural —
it was in the kitchen the whole time, nowhere near the router —
until the alibi collapses on one small detail: it *is* the router.

## The line

> I didn't drop the connection — I was in the kitchen the whole time, nowhere near the router. Wait. I AM the router. I want a lawyer.

## How to run

```sh
python3 main.py
```

This writes the single line to `/output/entry.txt` (mode 0644).
Set `MAKEFUN_OUTPUT` to point at a different output directory when
testing locally. Python 3, standard library only, no network access.
