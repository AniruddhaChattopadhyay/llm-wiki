- # LLM Wiki
    

- A personal knowledge base maintained by Claude Code.
    
- Based on Andrej Karpathy's LLM Wiki pattern.
    

- ## Purpose
    

- This wiki is a structured, interlinked knowledge base all my Twitter bookmarks, articles I read etc. 
    
- Claude maintains the wiki. The human curates sources, asks questions, and guides the analysis.
    

- ## Folder structure
    

- ```
    
- raw/ -- source documents (immutable -- never modify these)
 
- x-bookmarks -- all twitter bookmarks (immutable -- never modify these)
     
- wiki/ -- markdown pages maintained by Claude
    
- wiki/index.md -- table of contents for the entire wiki
    
- wiki/log.md -- append-only record of all operations
    
- wiki/ingest-manifest.tsv -- ledger of every ingested bookmark, keyed by tweet id (the source of truth for what has been ingested)
    
- ```
    

- ## Ingest workflow
    

- When the user adds a new source to `raw/` and asks you to ingest it:
    

- 1. Read the full source document
    
- 2. Discuss key takeaways with the user before writing anything
    
- 3. Create a summary page in `wiki/` named after the source
    
- 4. Create or update concept pages for each major idea or entity
    
- 5. Add wiki-links ([[page-name]]) to connect related pages
    
- 6. Update `wiki/index.md` with new pages and one-line descriptions
    
- 7. Append an entry to `wiki/log.md` with the date, source name, and what changed
    

- A single source may touch 10-15 wiki pages. That is normal.
    

- ## X bookmarks: tracking what is ingested
    

- Twitter/X bookmarks live in `x-bookmarks/` (immutable). Unlike `raw/` articles, these are ingested **theme-based**: synthesized into the interlinked concept pages under `wiki/`, NOT one summary page per tweet (there are 1,300+, most very short).
    

- `wiki/ingest-manifest.tsv` is the source of truth for what has already been ingested. One row per bookmark, keyed by the tweet's `id:` (the stable ASCII digits in each file's frontmatter). Columns: id, date, ingested_on, filename.
    

- **To find which bookmarks are NOT yet ingested**: extract `id:` from every `x-bookmarks/*.md` and diff against column 1 of `wiki/ingest-manifest.tsv`. The difference is exactly the new, un-ingested bookmarks. Always key on `id`, never on filename -- filenames contain smart quotes, `&`, and non-Latin characters that do not match reliably across tools.
    

- **To ingest new bookmarks**: (1) diff ids to get the new set; (2) read those files and fold them into existing concept pages, or create a new concept page when a cluster warrants it; (3) follow the page format and citation rules below, flagging contradictions and outdated claims across the date range; (4) append the new ids to `wiki/ingest-manifest.tsv`, update `wiki/index.md`, and append a `wiki/log.md` entry. For a large batch, a multi-agent workflow (tag every bookmark against the concept taxonomy, then one synthesis agent per page) is efficient; for a handful, ingest directly.

- New bookmark files are pulled from X with `scripts/fetch_x_bookmarks.py` (see `scripts/README.md`). Do not invent or rewrite files in `x-bookmarks/`.
    

- ## Page format
    

- Every wiki page should follow this structure:
    

- ```markdown
    
- # Page Title
    

- **Summary**: One to two sentences describing this page.
    

- **Sources**: List of raw source files this page draws from.
    

- **Last updated**: Date of most recent update.
    

- ---
    

- Main content goes here. Use clear headings and short paragraphs.
    

- Link to related concepts using [[wiki-links]] throughout the text.
    

- ## Related pages
    

- - [[related-concept-1]]
    
- - [[related-concept-2]]
    
- ```
    

- ## Citation rules
    

- - Every factual claim should reference its source file
    
- - Use the format (source: filename.pdf) after the claim
    
- - If two sources disagree, note the contradiction explicitly
    
- - If a claim has no source, mark it as needing verification
    

- ## Question answering
    

- When the user asks a question:
    

- 1. Read `wiki/index.md` first to find relevant pages
    
- 2. Read those pages and synthesize an answer
    
- 3. Cite specific wiki pages in your response
    
- 4. If the answer is not in the wiki, say so clearly
    
- 5. If the answer is valuable, offer to save it as a new wiki page
    

- Good answers should be filed back into the wiki so they compound over time.
    

- ## Lint
    

- When the user asks you to lint or audit the wiki:
    

- - Check for contradictions between pages
    
- - Find orphan pages (no inbound links from other pages)
    
- - Identify concepts mentioned in pages that lack their own page
    
- - Flag claims that may be outdated based on newer sources
    
- - Check that all pages follow the page format above
    
- - Report findings as a numbered list with suggested fixes
    

- ## Rules
    

- - Never modify anything in the `raw/` folder
    
- - Always update `wiki/index.md` and `wiki/log.md` after changes
    
- - Keep page names lowercase with hyphens (e.g. `machine-learning.md`)
    
- - Write in clear, plain language
    
- - When uncertain about how to categorize something, ask the user