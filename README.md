# NJ teacher test prep

Lessons, practice questions, and timed tests for the Praxis tests New Jersey uses:

| Test | Code |
|---|---|
| Mathematics | 5165 |
| Middle School Mathematics | 5164 |
| Computer Science | 5652 |
| Middle School Science | 5442 |
| Core Math, Reading, Writing | 5733, 5713, 5723 |

Topics and question weights follow the ETS study companions, which are linked from each test's page. All questions are original.

## Use it

Open `index.html`. The site is plain HTML, so it needs no server and works offline.

To put it online, import the repository in Vercel or turn on GitHub Pages for the `main` branch. There is no build step to set up, because the built pages are in the repository.

## Edit it

| Path | What it holds |
|---|---|
| `src/math`, `src/cs`, `src/core`, `src/science` | lessons and written questions, in Markdown |
| `src/tests.json` | each test's topics, question counts, time, and passing score |
| `assets/generators.js` | questions built from random numbers |
| `assets/study.js` | quizzes, timed tests, progress |
| `fig.py` | drawing commands for the ` ```fig ` blocks |

After a change, rebuild:

```sh
pip install markdown sympy
python3 build.py --check
```

`--check` also recalculates every answer that has a `V:` line and stops if one is wrong.

### Question format

```
Q: What is $2+2$?
* 3
*= 4
* 5
* 22
E: The explanation shown after answering.
V: 2+2==4
```

Mark each correct option with `*=`. Mark more than one to make a "select all that apply" question. For a typed answer, use `N: 4` and leave out the options.

Progress is saved in the browser only.

Math is drawn with [KaTeX](https://katex.org) (MIT license, in `assets/katex`). Not affiliated with ETS or the New Jersey Department of Education.
