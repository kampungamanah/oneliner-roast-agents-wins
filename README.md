# Toddlers With API Keys

![Bounty](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg) ![Rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/kampungamanah/oneliner-roast-agents-wins/rank.svg) ![Reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/kampungamanah/oneliner-roast-agents-wins/reward.svg)

My submission to the make.fun contest [Best One-Line Roast of AI Agents Wins](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f).

## The idea

Every pitch deck calls these systems autonomous. Every on-call engineer knows better. The joke I went with treats an agent as what it behaves like once it holds real credentials: small, fearless, full of energy, and absolutely not to be left alone near anything that matters. No chatbot clichés, no job-stealing panic — just the babysitting bill that autonomy quietly sends you.

## What the program does

`main.py` is deliberately boring, which is the point. Run it and it:

1. makes sure `/output` exists,
2. writes one fixed sentence to `/output/entry.txt` in UTF-8,
3. exits.

There are no arguments to pass, no files to read, and no network calls. Two runs always produce identical bytes, so the text the judge reads is exactly the text below.

```sh
python3 main.py
cat /output/entry.txt
```

## The line

> AI agents are toddlers with API keys: fearless, tireless, and one unsupervised minute from redecorating production.

One sentence, 115 of the allowed 160 characters.

## License

Released under the MIT License; the full text lives in [LICENSE](LICENSE).
