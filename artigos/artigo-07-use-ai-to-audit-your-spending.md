**By Junior Barra (Fintellect Lab), December 18, 2026**

![Hands sorting paper receipts with a calculator and notebook while budgeting at a wooden table](https://images.pexels.com/photos/5900228/pexels-photo-5900228.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=1)

*Photos provided by Pexels.*

You do not need to connect your bank account to use AI to track spending. A file you export yourself, cleaned of anything that identifies you, gives Claude or ChatGPT enough to categorize a month of purchases, total each category, and flag the subscriptions you forgot. Your password never leaves your bank. Neither does standing access to your accounts.

This guide is the manual version of the connected products we covered before. It takes about fifteen minutes the first time and less after that. Every privacy claim below comes from the official pages of Anthropic and OpenAI, checked on December 11, 2026, with links so you can read the same words we read.

> To use AI to track spending without sharing your password, export one to three months of transactions from your bank as a CSV file, delete every column except date, description, and amount, turn off model training in your AI settings, then upload the cleaned file with a prompt that asks for categories, totals, and subscriptions.

## Why use a CSV instead of connecting your account?

Connected finance products are convenient. They also ask for a lot. Claude Personal Finance can read up to 24 months of transactions from the accounts you link. ChatGPT Finances syncs balances, transactions, investments, and debts, and keeps that connection live until you disconnect it. Both are read-only, so neither can move your money. The open question was always how much of your financial life the company gets to see, and for how long. We walked through that trade in our guide on [whether it is safe to connect your bank account to AI](https://fintellectlab.blogspot.com/2026/12/is-it-safe-to-connect-your-bank-account.html).

A CSV export flips the control. You choose the account, the months, and the columns. The AI sees one file, once, with the identifiers already removed. There is no token to revoke later because there is no connection. When the audit is done, you delete the chat and the trail ends with it.

The cost is effort. You repeat the export every month, and the AI only knows what the file shows. For many beginners that trade is worth it, especially outside the US, where the connected products do not work yet at all.

## How do you export transactions from your bank?

Sign in to your bank on a computer if you can. Most banks hide the transaction download in the desktop version of online banking, under account activity, statements, or a download icon near the transaction list. Choose the account, pick a date range of one to three months, and select CSV as the file type. Spreadsheet format works too, and both Claude and ChatGPT accept it.

A few practical notes. Credit card accounts usually export the same way as checking accounts, and card spending is where subscriptions hide, so export both if you use both. If the download offers a running balance column, you will delete it in the next step anyway. Save the original file somewhere private and work on a copy. The original stays on your computer. Only the cleaned copy goes to the AI.

## How do you clean the file before uploading?

Open the copy in a spreadsheet program. Keep three columns: date, description, and amount. Delete everything else. That means account numbers, routing numbers, check numbers, running balances, and any column with your name or address. If your bank adds a category column, you can keep it as a hint or delete it and let the AI do the sorting from scratch.

Then read the description column with your own eyes. Banks sometimes write your name, a partial account number, or a payment note into the description itself. Transfers between your own accounts often carry the last digits of the other account. Remove or shorten anything that points back to you. Keep the merchant names, because the categories depend on them.

Here is what a cleaned file looks like. Every row is invented for this example:

| Date | Description | Amount |
| --- | --- | --- |
| 2026-11-03 | GROCERY STORE | -86.40 |
| 2026-11-05 | STREAMING SERVICE | -15.99 |
| 2026-11-07 | ELECTRIC UTILITY | -112.30 |
| 2026-11-09 | COFFEE SHOP | -6.75 |
| 2026-11-12 | MUSIC APP | -10.99 |
| 2026-11-15 | PAYROLL DEPOSIT | 1850.00 |

Three columns, no names, no account numbers. That is the whole privacy trick, and it works because the AI never needed the rest. Save the cleaned copy with a plain name like spending-november-clean.csv.

![Woman holding a credit card while reviewing her accounts on a laptop at home](https://images.pexels.com/photos/6969796/pexels-photo-6969796.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=1)

*Photos provided by Pexels.*

## What should you switch off before you upload?

This step matters more than the cleaning. Both companies may use your chats to improve their models, and an uploaded file is part of the chat.

On ChatGPT, data sharing for model improvement is enabled by default on the Free, Plus, and Pro plans. Open Settings, then Data controls, and turn off **Improve the model for everyone** before you upload anything ([OpenAI Help Center](https://help.openai.com/en/articles/7730893), checked December 11, 2026). Your chat history stays. Only the training use stops. OpenAI also offers Temporary chat, which does not appear in history, does not create memories, and is not used to improve models, although OpenAI says temporary chats may be retained for up to **30 days** for safety purposes.

On Claude, the equivalent control is the model improvement setting in Privacy Settings. Anthropic says that if you allow your chats to improve Claude, it may retain your data in de-identified form for up to **5 years** in its model training pipelines. Turn the setting off and Anthropic says it will not use your previous or new chats for future model training. Deleting a chat also keeps it out of future training. Claude has a stronger option for a one-off audit: Anthropic states it plainly, "Your Incognito chats are not used to improve Claude, even if you have enabled Model Improvement in your Privacy Settings" ([Anthropic Privacy Center](https://privacy.claude.com/en/articles/10023580), checked December 11, 2026).

One trap applies to both. If you tap the thumbs up or thumbs down button on the answer, the whole conversation, file included, can be kept and used for training even with the setting off. Admire the audit quietly. Do not rate it.

## Which AI should you use, Claude or ChatGPT?

Either one handles a cleaned CSV well. ChatGPT lists CSV and TSV among its supported spreadsheet uploads. Claude accepts CSV uploads for data analysis too, with a maximum file size of **30MB** per file, which is far more than a few months of transactions will ever weigh ([Claude Help Center](https://support.claude.com/en/articles/12111783), checked December 11, 2026). On Claude Free, Pro, Max, and Ultra plans, turn on code execution and file creation in Settings, under Capabilities, so Claude can run the numbers instead of estimating them.

Pick based on what you already use and which privacy switch you trust yourself to set. The prompt below works in both. If you want the deeper comparison of the connected products, read [Claude vs ChatGPT for personal finance, side by side](https://fintellectlab.blogspot.com/2026/12/claude-vs-chatgpt-for-personal-finance.html) before you decide anything permanent.

## What prompt should you paste?

Upload the cleaned file, then paste this prompt and adjust the month:

> Here are my bank and card transactions for November 2026. Columns: date, description, amount. Spending is negative, income is positive. Personal details have been removed.
>
> 1. Put every transaction into one category: housing, groceries, eating out, transport, bills and utilities, subscriptions, shopping, health, entertainment, fees and interest, transfers, income, other.
> 2. Show a table with the total and the number of transactions per category. Show your arithmetic so I can check the totals.
> 3. List every recurring charge you find, with the merchant, amount, and how often it appears.
> 4. Flag the five largest purchases and any merchant that appears three or more times.
> 5. List anything you could not categorize with confidence. Do not guess. Ask me instead.

Two lines in that prompt do heavy lifting. "Show your arithmetic" forces the AI to expose its sums, which makes errors visible. "Do not guess" stops it from filing a mystery charge under shopping and moving on. AI tools categorize merchant names well and invent confidently when a description is cryptic, so the unsure list is where your attention belongs.

## How do you check the audit before you trust it?

Compare the category totals against your bank app or statement for the same period. The grand total of spending in the audit should match the money that left the account, allowing for transfers between your own accounts, which the prompt files separately. If the totals disagree, ask the AI to recount and show which rows it included. A mismatch usually means a duplicated export row or a payment counted twice, once on the card and once leaving checking to pay the card.

Then read the subscriptions list like a bill. Every recurring charge you recognize is fine. Every one you do not recognize is either a forgotten trial, a price increase, or something to dispute with your bank. The audit cannot cancel anything for you. It can only point. Canceling happens at the merchant, and disputing happens at the bank.

Repeat monthly with the same categories. The value is in the comparison: groceries up, eating out down, a subscription that quietly doubled. One audit is a photograph. Three in a row are a trend.

## CSV upload vs connected account: which fits you?

| Question | Cleaned CSV upload | Connected account (Claude or ChatGPT) |
| --- | --- | --- |
| What the AI can see | Only the months and columns you send | Balances, debts, investments, and up to 24 months of transactions on Claude |
| Password or bank access | None. You export the file yourself | Sign-in through Plaid; the AI never sees your password |
| Effort | Export and clean every month | Connect once, data stays synced |
| Works outside the US | Yes, any bank that exports CSV | No. Both finance products are US-only today |
| How you end it | Delete the chat | Disconnect; ChatGPT deletes synced data within 30 days |
| Training risk | Your training setting governs the chat | Claude hub chats are excluded from training; ChatGPT follows your setting |

Sources for the table: Anthropic and OpenAI help and privacy pages linked in this article, checked December 11, 2026. Full links are in the Sources section below.

Choose the CSV if you want the smallest possible exposure, live outside the US, or only audit a few times a year. Choose a connection if you want a live dashboard and accept that the company reads your accounts on an ongoing basis. Plenty of people start with the CSV, learn where the money goes, and never feel the need to connect anything.

## Sources

- Anthropic Privacy Center, "Is my data used for model training?" (consumer plans, Incognito chats, feedback): [privacy.claude.com](https://privacy.claude.com/en/articles/10023580)
- Anthropic Privacy Center, "How long do you store my data?" (up to 5 years de-identified if you allow improvement): [privacy.claude.com](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data)
- Claude Help Center, "Create and edit files with Claude" (CSV uploads, 30MB per file): [support.claude.com](https://support.claude.com/en/articles/12111783)
- OpenAI Help Center, "Data controls in ChatGPT" (training switch, Temporary chat, feedback): [help.openai.com](https://help.openai.com/en/articles/7730893)
- OpenAI Help Center, "Uploading files and audio to ChatGPT" (supported spreadsheet formats including CSV): [help.openai.com](https://help.openai.com/en/articles/8555545-file-uploads-with-gpts-and-advanced-data-analysis-in-chatgpt)

## FAQ

### Can I use AI to track spending without connecting my bank account?

Yes. Export one to three months of transactions from your bank as a CSV file, delete every column except date, description, and amount, and upload the cleaned file to Claude or ChatGPT. The AI categorizes the rows, totals each category, and lists recurring charges. No password and no standing bank access change hands.

### Is it safe to upload my bank transactions to ChatGPT or Claude?

It is safer after two steps. First, clean the file so it holds no name, account number, or balance. Second, turn off model training: "Improve the model for everyone" in ChatGPT Data controls, or the model improvement setting in Claude Privacy Settings. Temporary and Incognito chats add another layer, and deleting the chat afterward ends the trail.

### What columns should I delete from the CSV before uploading?

Keep date, description, and amount. Delete account numbers, routing numbers, check numbers, running balances, and any column with your name or address. Then scan the description column itself, because banks sometimes write your name or partial account digits into transfer descriptions. Merchant names stay, since the categories depend on them.

### Does Claude or ChatGPT train on files I upload?

Your training setting governs the chat, file included. ChatGPT enables data sharing by default on Free, Plus, and Pro until you turn it off in Data controls. Claude uses consumer chats for improvement when the setting allows it, and may keep de-identified data for up to 5 years. Incognito and Temporary chats are excluded from training.

### How often should I run a spending audit like this?

Monthly matches how bills and subscriptions actually charge you. Export the same accounts, keep the same categories, and compare totals against last month and against your bank statement. One audit shows where money went. A run of monthly audits shows what is growing, what shrank, and which recurring charge deserves to be canceled.

---

*Junior Barra is a photographer, documentarist and videomaker from Fortaleza, Brazil, explaining personal finance in plain English since 2026. Fintellect Lab is education, not financial advice. [About Junior Barra](/p/about.html)*

*Last updated: December 18, 2026.*

*This article is for general information only and is not financial advice. Product features, prices, and availability change often. When in doubt, ask a licensed financial professional.*

*Facts checked on December 11, 2026 — prices and features may change; verify on the official page.*

*Drafted with AI assistance and fact-checked against official sources.*

## Related reading

- [Whether it is safe to connect your bank account to AI, and how to disconnect](https://fintellectlab.blogspot.com/2026/12/is-it-safe-to-connect-your-bank-account.html)
- [Claude vs ChatGPT for personal finance: price, privacy, and how to disconnect](https://fintellectlab.blogspot.com/2026/12/claude-vs-chatgpt-for-personal-finance.html)
- [What Claude Personal Finance can see in your bank and investment accounts](https://fintellectlab.blogspot.com/2026/12/what-is-claude-personal-finance-what-it.html)
