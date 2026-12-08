# Prompts used to build the front end

BA777, Team B09 (Cohort B, Team 9). Tool: Claude Code (desktop app).
All prompts were typed by Jim Wang, in the order below. Some were written in Chinese; the English translation is under each one.

## Building the page

**1.**
> 对的我需要你现在帮助我开始做这个front end

Right, I need you to help me start building this front end now.

What Claude Code did:
- Wrote `build_data.py` to pull summary tables from `ba777-group9.team9.complaints_clean` and `team9.state_population` (company by issue by year, purchase dispute sub-issues, state by issue by year, customer tags by issue).
- Wrote `pack_data.py` to turn those tables into `data.js`.
- Built `index.html` with four tabs (Company, State, Issue, Customer groups), each with a picker, four headline numbers, charts with hover details and a "See the numbers" table.
- Checked the page against the notebook: 313,144 complaints in total; Bank of America 52.7% money back on purchase disputes; DC 39.0 complaints per 100,000 residents; Servicemembers 71.3% closed with only an explanation.
- Tested every tab in a browser at desktop and phone width and fixed what looked wrong (axis ticks, the "0" label, a sentence on the Customer groups tab).

## Making the page look better

**2.**
> 我想知道怎么修改能让整个页面更加精美

How can we change the page to make it look more polished?

Claude Code suggested six changes:
1. Chart titles that state the finding, updated for whatever the reader picks.
2. A header banner with four headline numbers.
3. Arrows on the headline numbers showing how far each is above or below the comparison.
4. The 52-state ranking shows the top 10 plus the selected state, with a button to show all 52.
5. The tab bar stays at the top while scrolling and fits on a phone.
6. Short animations when a selection changes, and a footer with the team and a link to our Tableau dashboard.

**3.**
> Do all six

Claude Code made all six changes, then checked the new titles for unusual picks (a credit bureau, the same company on both sides, DC, the "Both" customer group) and tested again at desktop and phone width.

## Putting it online

**4.**
> GitHub Pages

**5.**
> 我希望你能按照我之前的差不多逻辑 因为我的这个课叫做BA777 b09的意思是cohort b team9 所以你可以按照什么最make sense开始帮我放入 但是prompt的部分还需要修改

Follow the same naming logic as before: the course is BA777, and B09 means Cohort B, Team 9. Name and upload it in the way that makes the most sense, but the prompts part still needs to be revised.

Claude Code named the repository `BA777-B09-Credit-Card-Complaint-Explorer` (the same pattern as our notebook file), rewrote this file and created the repository. Jim uploaded the six files.

**6.**
> 托好了 然后最后我希望你能把名字改成没有explorer的版本

Done dragging the files in. Finally, I want the name changed to a version without "Explorer".

Claude Code renamed the repository to `BA777-B09-Credit-Card-Complaint`, turned on GitHub Pages and added the links to the notebook.

**7.**
> 好吧那不用变 变回去吧

OK, then it doesn't need to change. Change it back.

Claude Code renamed the repository back to `BA777-B09-Credit-Card-Complaint-Explorer` and updated the links in the README, this file and the notebook.

## Questions asked along the way

These did not change the page, but they are part of the conversation:
- 还需要什么来着 只有front end了是嘛 (What else do we still need? Only the front end, right?)
- front end 是什么 (What is the front end?)
- 我想知道prompts是什么 (What are "prompts"?)
- 我想知道你给我打开的这两个哪个是真的 还是两个都是 (Of the two pages you opened for me, which one is the real one, or are both?)
- 我要拖所有的文件是嘛一共6个 (Do I drag all the files? Six in total?)
- 我想知道这个explorer在这个标题的作用是什么 (What does "Explorer" do in the title?)
