# The World in One Image — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ukyo9k/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ukyo9k/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Entry for the [make.fun bounty **news-image-20261128**](https://make.fun/bounty/news-image-20261128): sum up Saturday 28 November 2026's world news in one image.

The poster (`entry.png`, 1024×1024) is drawn from scratch with Pillow by `draw_poster.py`: a masthead naming the date, and six panels — one per story — each with a short headline, a one-line summary and a simple drawn pictogram.

## The six stories

1. **Afghanistan — Blast beside school kills seven pupils.** An explosion at a mining-explosives depot next to a middle school in Kunar killed seven students and injured about 99. *(Reuters / AP)*
2. **Ukraine war — Record drone night over Russia.** Moscow says its air defences downed 1,246 Ukrainian drones overnight; Kyiv proposed a Black Sea ceasefire to let food exports flow. *(Reuters)*
3. **Taiwan — Taiwan votes as China sends warplanes.** Local elections and a referendum on reversing the nuclear-free energy policy, held as 33 Chinese warplanes and eight warships operated around the island. *(Reuters / AP)*
4. **Australia — Victoria turns after 12 years of Labor.** The Liberals won a landslide in Victoria's state election; Jess Wilson is set to become the state's first popularly elected woman premier. *(Reuters / AP)*
5. **Kenya — Cult leader guilty over 123 deaths.** Paul Mackenzie was convicted of manslaughter for 123 followers he told to fast to death in Shakahola forest; he is already serving a 200-year sentence for murdering 191 people. *(Associated Press)*
6. **Germany — Record €556bn budget passes.** The Bundestag approved the 2027 budget by 317 votes to 260, with €210.4bn of new borrowing — the second-highest since WWII. *(Reuters)*

## Run it

```sh
python3 draw_poster.py   # redraw entry.png from scratch
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

`main.py` uses only the Python standard library: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Two runs produce byte-identical output.
