# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Sidiq66/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Sidiq66/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image that sums up the world news of Saturday 28 November 2026, drawn as a newspaper front page. The lead: a blast at a mining explosives depot beside a primary and middle school in Asadabad, Kunar, kills 10 people and wounds 110, most of them children. Around it: Russia says it downed 1,246 Ukrainian drones in a record night while Kyiv offers a Black Sea truce; Taiwan votes in local elections, the KMT holds Taipei and voters back nuclear power again as 33 Chinese warplanes fly near the island; a landslide in Victoria ends 12 years of Labor rule, with Jess Wilson set to become the state's first elected female premier; and a Myanmar airstrike hits a wedding in Moe Bye, killing 21 people including five children. Every fact was checked against at least two news sources on the morning of 29 November (AP, Reuters, AFP, BBC, AAP among them), and the tempting leftovers were left out on purpose: the Mackenzie verdict belongs to Friday the 27th, the MSF deaths in Gaza happened Friday night, and Spain votes on Sunday the 29th. The page is drawn programmatically by `build_image.py` (PIL, no photographs, no downloaded assets); `main.ts` checks the picture against the gate's limits and places it at the output path as `entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Regenerate the picture from scratch (needs Python 3 with Pillow and the DejaVu fonts):

```sh
python3 build_image.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=x9j98tfg&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
