# NJ teacher test prep

Lessons, practice questions, and full-length practice exams for the Praxis tests New Jersey uses:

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
| `src/exams` | practice exams, one file for each, named `test-number.md` |
| `src/tests.json` | each test's topics, question counts, time, and passing score |
| `assets/generators.js` | questions built from random numbers |
| `assets/study.js` | quizzes, random timed tests, progress |
| `assets/exam.js` | practice exams, calculator, estimated score |
| `fig.py` | drawing commands for the ` ```fig ` blocks |
| `art.py` | the scenery in the page headers, and the route shields |
| `src/signs.json` | the symbol on each lesson's route shield |
| `assets/study.css` | the look. Each subject has one road-sign color, `--sign` |

After a change, rebuild:

```sh
pip install markdown sympy
python3 build.py --check
```

`--check` also recalculates every answer that has a `V:` line and stops if one is wrong.

Every lesson needs at least one ` ```fig ` block and a symbol in `src/signs.json`. The build stops if either is missing.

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

### Practice exams

To add an exam, create a file such as `src/exams/5165-3.md`. The build stops if the number of questions in each topic doesn't match `src/tests.json`. The format is the same as above, with these additions:

| Line | Meaning |
|---|---|
| `Q[lesson-id]: …` | a question, linked to the lesson that teaches it. Write `Q[IA lesson-id]:` to count it under another topic |
| `P: …` | a passage, table, or graph for the questions that follow. An empty `P:` ends it |
| `G: A \| B` and `R: text => 1` | a table where each row gets one choice. The number is the correct column |
| `N: 3/4` | an answer typed as a fraction |
| `K:` | keep the choices in this order. Otherwise they are shuffled once, and numbers stay in order |
| `S: Name \| 40` | a separate timed section, in minutes |
| `W[lesson-id]: …` | an essay. `E:` holds the scoring guide and sample |

The estimated score is a straight line between the chance score (`chance` in `src/tests.json`) and 95% correct. It matches the three published points that were found: 39 of 60 is 159 on 5165, 38 of 60 is 157 on 5164, and 61 of 100 is 152 on 5442.

Progress is saved in the browser only.

Math is drawn with [KaTeX](https://katex.org) (MIT license, in `assets/katex`). The typeface is [Overpass](https://github.com/RedHatOfficial/Overpass) (SIL Open Font License, in `assets/fonts`), which is based on US highway sign lettering. Not affiliated with ETS or the New Jersey Department of Education.
