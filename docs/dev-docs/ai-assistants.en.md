# Documentation for AI assistants

You can hand this documentation to an assistant as a whole, and it will answer integration
questions from the docs instead of guessing. Nothing to register, nothing to set up on our
side.

## The whole documentation in one file

```
https://docs.smproxy.io/llms-full.txt
```

A plain text file with every page in sequence, about 95 KB. It fits into the context of any
current model. Use it when your assistant can read a URL but cannot search a website.

A page index with short descriptions, for when you need one section rather than the whole
corpus:

```
https://docs.smproxy.io/llms.txt
```

Both files follow the [llms.txt](https://llmstxt.org/) format, which common assistants and
developer tools understand.

## A single page as Markdown

Any page is available in its source form, without the site layout — less for an assistant to
trip over. The files live in the documentation repository:

```
https://gitlab.com/smproxy/docs/-/raw/main/docs/dev-docs/wireguard.en.md
```

The Russian version of the same page has no `.en` suffix:

```
https://gitlab.com/smproxy/docs/-/raw/main/docs/dev-docs/wireguard.md
```

## How to check the assistant is really reading the docs

Ask it which AmneziaWG version introduced the `i1`–`i5` parameters. The correct answer is
**0.2.16**. That fact is not in a model's general knowledge: if the assistant gets it right,
it genuinely read our pages instead of inventing an answer.

## If you are building an assistant for your own panel

The simplest arrangement that works: put `llms-full.txt` into the context when a
conversation starts, and refresh it once a day. The documentation changes along with the
app, and the file always matches the current state — it is rebuilt automatically on every
edit.
