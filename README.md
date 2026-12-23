# Hi, I'm Aniket

I'm finishing an M.S. in Computer Science at Cal State Long Beach (January 2027). I build compilers, web products and iPhone apps, and I like measuring whether they actually work.

## Things I've built

### [minigpu-backend](https://github.com/aniket-aniket/minigpu-backend)

A small GPU-style compiler back end in C++17, plus a simulator to run what it produces. No GPU needed.

- Two register allocators, an instruction scheduler and a cycle-level simulator, all checked against a reference interpreter.
- Across ten test kernels, reordering instructions after register allocation helped most: 1.06x to 1.23x faster on average.
- Graph coloring, the more complex allocator, lost to the simpler one when memory was slow. [The benchmark write-up](https://github.com/aniket-aniket/minigpu-backend/blob/main/docs/BENCHMARKS.md) explains why.

### [Cardsight](https://github.com/aniket-aniket/cardsight)

<img src="https://raw.githubusercontent.com/aniket-aniket/cardsight/main/AppStore/screenshots-6.3in/01-result.png" width="170" align="right" alt="Cardsight showing a scanned card and its market price">

An iPhone app that identifies a Pokémon card from a photo and shows its market price. Built with SwiftUI and Apple's Vision framework.

- Text recognition and image matching run on the phone.
- Tells apart reprints with the same artwork by reading the set number.
- Shows how confident it is, and says so when no price is available instead of guessing.

<br clear="right">

## Also working on

- **Heardex** (co-founder): a pre-launch social listening product. Next.js, PostgreSQL and Gemini.
- **[Stock trading agent](https://github.com/aniket-aniket/stock-trading-agent)**: researches stocks overnight in Python, then places simulated trades in one AI session a day. Designed by two industry mentors; I was the primary implementer.

## Get in touch

[LinkedIn](https://www.linkedin.com/in/fnu-aniket-262511201/)
