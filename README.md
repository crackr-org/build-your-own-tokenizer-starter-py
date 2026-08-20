# Build a Tokenizer from Scratch

This is your implementation repository for the **Build a Tokenizer from Scratch** project on Crackr.

You will begin with a small word-level tokenizer, then work down to Unicode and UTF-8 bytes before building and optimizing a byte-level BPE tokenizer. The project instructions, explanations, and required interfaces live in Crackr. Your code lives here.

## How to work through the project

1. Open your current task in Crackr.
2. Implement its requirements in this repository.
3. Commit and push your changes to `main`.
4. Crackr will detect the commit and, when the task includes automated evaluation, run the relevant tests against it.

Each task builds on the code from the previous one, so keep your implementation clean and preserve working behavior as the tokenizer grows.

## Starting point

The repository begins with [`simple_tokenizer.py`](./simple_tokenizer.py), the scaffold used by the first implementation task.

Later tasks will ask you to introduce additional files and interfaces, including the byte-level BPE tokenizer. Follow the current task in Crackr rather than trying to implement the entire project at once.

## Local setup

Use Python 3.14 and work in a virtual environment:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Install any task-specific dependency when the project introduces it.

## A few rules

- Build the tokenizer yourself instead of delegating its behavior to an existing tokenizer library.
- Keep the filenames, class names, and public methods required by each task so the evaluator can find them.
- You may organize private helpers and internal state however you want.
- Commit working checkpoints as you go.

## Push your work

```bash
git add .
git commit -m "Implement the current tokenizer task"
git push
```

Then return to Crackr to inspect the result and continue to the next task.
