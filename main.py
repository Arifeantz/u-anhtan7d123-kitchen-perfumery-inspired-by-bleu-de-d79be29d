import os

TEXT = """Blue Kitchen, inspired by Bleu de Chanel — 50 g.
Oils 10.0 g (20%) + perfumer's alcohol 40.0 g = 50.0 g.
Top: lemon 2.0 g, mint 0.6 g. Heart: grapefruit 1.8 g, ginger 0.8 g.
Base: cedarwood 2.2 g, sandalwood 1.8 g, incense 0.8 g. Total oils 10.0 g.
On a kitchen scale, weigh base oils into a glass jar first, then heart,
then top. Swirl. Add alcohol slowly, cap, shake 30 seconds.
Macerate 14 days in a dark, cool cupboard; shake daily the first week,
rest 2 days, coffee-filter if cloudy, bottle, store dark and cool.
Patch test: dab one drop of diluted perfume inside your elbow, wait
24 hours; do not use if red or itchy. Keep from eyes and flames."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
