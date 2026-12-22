# ExamTopics JSON Cache

This repository hosts **easily accessible cached data** from the [ExamTopics](https://www.examtopics.com/) website in **raw JSON format**, auto-updated regularly.

## What is this?

- A structured JSON cache of ExamTopics exam questions.
- Automatically fetched and kept up to date.
- No HTML scraping – just raw, structured data for programmatic use.

## Format

- Each exam (e.g., `az-900.json`, `aws-saa.json`) is a JSON file.
- Contains:
  - Question text
  - Options
  - Answer(s)
  - Explanations
  - Metadata like question ID, votes, tags (if available)

> Note: This repo provides **raw JSON**. The one web interface is a practice page for AZ-104, described below.

## AZ-104 practice page

Open `az-104/index.html` in a browser. It needs no server or install. You can search and filter questions, check answers, and take a marked quiz. Progress is kept in your browser.

After updating the `Microsoft/AZ-104_*.json` files, rebuild its data with `python3 az-104/build.py`.

The source files don't include the case-study scenarios, so those are kept in `az-104/cases.json`. Two come from the AZ-100 version of the same case studies. The third is partial: its original tables plus details from comments.

The `gh-pages` branch holds an encrypted copy that asks for a password. To rebuild it, run `PAGE_PASSWORD='...' node az-104/encrypt.mjs <output-dir>` and commit the output to that branch. The password isn't stored in this repo. It protects only the hosted page: the question data on the other branches is as visible as the repo itself.

## 🛠 Parsing Tool

I also built a Go CLI tool called [`examtopics-downloader`](https://github.com/thatonecodes/examtopics-downloader) that **parses this JSON** and provides a terminal-based interface for:

- Viewing questions
- Filtering by tags or keywords
- Exporting to nicely formatted markdown file
