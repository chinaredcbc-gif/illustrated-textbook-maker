# Chapter Blueprint 章节蓝图 (v3 — 10 parts / v4 资产卡加可用版)

Every chapter has these 10 parts, in this order. Missing a part means the chapter is not a textbook.

## 1. 本章一句话
- State in one sentence what the user will be able to do after this chapter, not what the chapter is about.
- Good: 学完你能判断一段程序到底是普通 AI 还是 Agent.
- Bad: 本章介绍 Agent 的概念.

## 2. 知识图
- One diagram that teaches the main mechanism of the chapter.
- Follow `diagram-playbook.md` for type choice and caption rules.

## 3. 白话讲解
- Analogy first, accurate wording second, following `plain-language-rules.md`.
- ★ Density limit: at most 4 short paragraphs. More content = split the lesson (book-mode), do not lengthen the page.
- Cover only the points needed for the check at the end.

## 4. 完整例子
- One example worked from the first step to the last result, following `worked-example-rules.md`.

## 5. ★ 动手练习 (v2)
- Runnable block + expected result + one variant exercise, following `practice-layer.md`.
- Must exercise the same point as part 8's check.

## 6. 易懵点
- List 2 to 3 confusion points.
- For each: the wrong idea, why it is tempting, and the one sentence that fixes it.
- Source them from real learner mistakes, the user's past questions, or the contrast the diagram shows. Never invent a confusion point nobody has.

## 7. 本章覆盖 + 出处 + 转录稿 (v2 覆盖 / ★★ v3 出处与转录)
- The spec `coverage` sentence: what of the source was read, what was not. See `source-handling.md`.
- ★★ The spec `timestamps` list: the source position of this lesson's point (video timestamp/range, or document page/section), rendered as the 知识点出处 block.
- ★★ The spec `transcript` note: how the transcript was obtained and where its file lives, or the recorded failure reason / why no transcript applies.

## 8. 3 分钟过关检查
- One small task or 2 to 3 questions the user can finish in under 3 minutes.
- Write the pass standard in plain words.
- A failed check points back to the exact section to reread. Name that section.
- ★ The check must test the same point the practice (part 5) exercised.

## 9. ★★ 资产附录 (v3 新增 / ★ v4 卡结构)
- Every asset extracted from this lesson's source segment, as asset cards — each card is: 原文 (archival text) + 可用版 (usable version, marks cleaned, 【换成你的××】 placeholders) + 出处 (source position) + 可信度 逐字·部分·大意 + 用途 + 哪里可以改 — following `asset-extraction.md`. A card without a usable version fails checker item 16.
- Sits after the check, before 学完再看. Asset text is source content, not an outside link.
- If the source segment genuinely has no asset, say so in the coverage/transcript note and in the delivery message — checker item 14 failing is then an explained exception, not a hidden one.

## 10. 学完再看
- Outside links only here, each with one line on what it adds beyond this chapter.
- If a link adds nothing beyond this chapter, drop it.
