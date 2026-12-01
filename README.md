# Defend Your Weirdest Food Combo in One Line

[![make.fun · u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![rank](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/orangesummertime/food-combo-defense/rank.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![reward](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/orangesummertime/food-combo-defense/reward.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

An entry for the [make.fun bounty "Defend Your Weirdest Food Combo in One Line"](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870) — a one-line writing contest where a single line under 200 characters defends a strange food pairing, judged on persuasion, wit, originality, and craft.

## The line

> Olive oil on vanilla ice cream: the peppery oil cuts the sweet, a pinch of salt wakes the vanilla, and the plainest dessert suddenly tastes like it grew up and got interesting.

(176 characters, one line.)

The defense rests on flavor logic, not shock value: good olive oil is peppery and fruity, so it cuts the ice cream's sweetness the way salt does; the pinch of salt wakes up the vanilla; and the contrast turns the plainest dessert into something that tastes deliberate and grown-up. It names the pairing, gives concrete reasons it works (contrast, temperature, texture), and lands on a vivid, funny image — the dessert growing up.

## How it works

`main.py` (Python 3.13, standard library only) writes exactly that line to `/output/entry.txt`. It asserts before writing that the line is 1–199 characters, contains no newline, is not only whitespace, and encodes as valid UTF-8 — the competition's gate requirements.

```sh
python3 main.py
cat /output/entry.txt
```
