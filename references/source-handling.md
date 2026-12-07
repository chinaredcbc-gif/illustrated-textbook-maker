# Source Handling 素材处理 (v3 转录前置)

## Transcript first for video (v3 hard rule)

For ANY video source, the transcript comes before everything else:

1. Look for an existing transcript/subtitles first (platform subtitles, an attached .srt/.vtt, a transcript the user already has). If it exists and covers the whole video, use it.
2. If none exists, actually transcribe: use an available transcription route (connector, local model — see the transcribe-recordings skill) on the original audio. Produce a TIMESTAMPED transcript (each segment carries its start time).
3. Save the transcript as a file beside the textbook output (e.g. `transcript.txt` / `transcript.srt` in the same folder as the chapter HTML) and record it in every chapter spec's `transcript` field: source method + file path.
4. Only if transcription genuinely fails may you fall back to frame/shot analysis — and then `transcript` must record the failure: what routes were tried and where each got stuck (e.g. "本地无 whisper 模型且 faster-whisper 未安装；云端转录未授权"). The delivery message must repeat that failure out loud. Silently substituting frames for a transcript is forbidden — that is exactly the failure this rule exists to prevent.
5. A video chapter must cite at least one measured detail (timestamp, duration, setting) — no measured detail, no chapter. Knowledge points are extracted FROM the transcript, and each point's timestamp range goes into the spec `timestamps` field.

Non-video sources: the `transcript` field states why no transcript applies (e.g. "源材料为文字网页，无音轨") — the field is never simply omitted.

## Ingest by type — try in this order, do not stop at the first failure

- Link or course page: ① fetch page text (browser.open). ② If that is empty/JS-blocked/truncated, use a live browser task to read the rendered page. ③ If still blocked, say so and work only from what was actually obtained — never fill gaps from the title or table of contents.
- Video (Bilibili / Douyin / YouTube / local file): transcript first, per the hard rule above. Frames are for ASSET extraction (prompts/settings on screen — see `asset-extraction.md`) and for verifying what the transcript describes, not a replacement for the transcript.
- PDF or document: read the document, keep its own good examples, note the page each point came from in the spec `sources`/`timestamps` fields.
- Feishu / Notion / knowledge-base pages: treat a screenshot or export as an outline to teach from, not the teaching itself; fetch the linked sub-pages too when accessible, and list which sub-pages could not be fetched in `coverage`.
- Screenshots: read the text and structure in the image; if a screenshot carries a prompt or settings, it is an asset — extract it per `asset-extraction.md`.
- Long sources (> ~8000 chars fetched): chunk by the source's own headings, extract points per chunk, then merge — never summarise the whole thing from the first chunk.

## Extract

- List the knowledge points in teaching order, with what each point depends on, and the source position (timestamp range or page/section) of each point.
- Merge points that say the same thing in different words.
- Mark a point the source mentions but never explains. Teach it from verified knowledge and note in the spec that the source left it unexplained, or drop it and say so in the delivery message.
- Extract every asset (prompt / code / command / settings) per `asset-extraction.md` while extracting points — not as an afterthought.

## Coverage field (v2 mandatory, kept)

Every spec carries `coverage`: one plain sentence stating what was read (e.g. "读完了正文 1–3 节和全部代码") and what was not (e.g. "第 4 节视频无字幕，未覆盖"). The renderer prints it on the page; the delivery message repeats it. Missing coverage = checker fail (item 12).

## Transcript field (v3 mandatory)

Every spec carries `transcript`: how the transcript was obtained (existing subtitles / which transcription route / not applicable for text sources) plus the transcript file path, or the recorded failure reason. Rendered on the page as the 转录稿 note. Missing transcript note = checker fail (item 13).

## Never do

- Never copy long passages from the source into the teaching sections. Teach in your own plain words, with the source linked in 学完再看. (Asset cards are the exception: assets are quoted verbatim on purpose, in the 资产附录 only.)
- Never present a link list as a finished chapter.
- Never claim the whole course was covered when only part was read.
- Never build a chapter from a table of contents alone.
- Never use frames as a silent substitute for a missing transcript.
