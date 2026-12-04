# Evaluation report

Models: gpt-oss-120b, gpt-oss-20b, qwen3.8-27b on Groq. Checks passed: **27/27**.

## AI engineer x Aarav: score 89 (PASS)

evidence valid ok, bullets honest ok, 5 interview questions ok, 'sql' judged met ok, 'llm' judged met ok, 'aws' judged missing/partial ok

| Req | Need | Status | Evidence |
|---|---|---|---|
| Strong Python | must | met | Built a document question answering bot over loan agreements; Cleaned and joined repayment data in pandas and SQL (Postgre; Ran weekly lab sessions for 60 students and wrote auto-grade; Expense categoriser: fine-tuned a small text classifier on 8 |
| pandas | must | met | Cleaned and joined repayment data in pandas and SQL (Postgre |
| Hands-on experience building with LLMs or agent frameworks | must | met | Built a document question answering bot over loan agreements |
| Solid SQL | must | met | Cleaned and joined repayment data in pandas and SQL (Postgre |
| Understanding of how to evaluate ML or LLM outputs | must | met | Wrote a test set of 120 questions and tracked answer accurac |
| Clear written communication | must | met | Ran weekly lab sessions for 60 students and wrote auto-grade |
| FastAPI or another web framework | nice | met | Exposed the bot through a FastAPI service used by 15 interna |
| Docker | nice | met | Expense categoriser: fine-tuned a small text classifier on 8 |
| Cloud platform (AWS or GCP) | nice | missing |  |
| Experience with retrieval (vector databases, embeddings) | nice | met | Built a document question answering bot over loan agreements |
| Background in finance, accounting or economics | nice | met | Machine Learning Intern, FinPilot Analytics (Jun 2024 to Dec; Built a document question answering bot over loan agreements; Cleaned and joined repayment data in pandas and SQL (Postgre; Expense categoriser: fine-tuned a small text classifier on 8 |
| Open source contributions or public projects | nice | missing |  |

**Rewritten bullets**

- Built a document question answering bot over loan agreements using LangChain and a FAISS vector index
  → Developed a document question‑answering bot for loan agreements using LangChain and a FAISS vector index
- Wrote a test set of 120 questions and tracked answer accuracy, raising it from 61% to 83% by improving chunking
  → Designed a 120‑question test set and enhanced chunking to lift answer accuracy from 61% to 83%
- Exposed the bot through a FastAPI service used by 15 internal analysts
  → Deployed the bot via a FastAPI service adopted by 15 internal analysts
- Cleaned and joined repayment data in pandas and SQL (PostgreSQL) for a default risk dashboard
  → Cleaned and joined repayment data in pandas and PostgreSQL to build a default‑risk dashboard

**Interview questions**

- [Gap] How would you set up and manage a simple LLM inference pipeline on AWS SageMaker, including model deployment and scaling considerations?
- [Gap] Describe how you would use GCP BigQuery and Cloud Functions to automate data ingestion for a financial risk dashboard.
- [Strength] In your internship, you improved QA bot accuracy from 61% to 83% by refining chunking. What specific chunking strategy did you implement and why did it help?
- [Strength] You deployed a fine‑tuned text classifier with Docker. Walk me through the Dockerfile and the steps you took to ensure reproducibility and efficient inference.
- [Behavioural] Tell me about a time when you had to explain a complex technical solution to non‑technical stakeholders. How did you ensure they understood and were on board?

## AI engineer x Meera: score 22 (PASS)

evidence valid ok, bullets honest ok, 5 interview questions ok, 'llm' judged missing ok, 'sql' judged missing ok, 'economics' judged met ok

| Req | Need | Status | Evidence |
|---|---|---|---|
| Strong Python | must | partial | Stata, Excel, basic Python, econometrics, report writing, pu |
| pandas | must | missing |  |
| Hands-on experience building with LLMs or agent frameworks | must | missing |  |
| Solid SQL | must | missing |  |
| Understanding of how to evaluate ML or LLM outputs | must | missing |  |
| Clear written communication | must | met | Ran regressions on the effect of a cash transfer scheme and ; Presented findings to a panel of 30 state officials |
| FastAPI or another web framework | nice | missing |  |
| Docker | nice | missing |  |
| Cloud platform (AWS or GCP) | nice | missing |  |
| Experience with retrieval (vector databases, embeddings) | nice | missing |  |
| Background in finance, accounting or economics | nice | met | M.A. Economics, Example University, 2026 |
| Open source contributions or public projects | nice | missing |  |

**Rewritten bullets**

- Cleaned household survey data for 12,000 families in Stata and Excel
  → Cleaned household survey data for 12,000 families using Stata and Excel
- Ran regressions on the effect of a cash transfer scheme and wrote a 20 page policy brief
  → Executed regressions on cash transfer scheme impacts and authored a 20‑page policy brief *(check these added words are true: Executed, impacts)*
- Presented findings to a panel of 30 state officials
  → Presented findings to a panel of 30 state officials
- Built weekly sales reports in Excel and tracked campaign results across 4 cities
  → Built weekly sales reports in Excel and tracked campaign results across four cities

**Interview questions**

- [Gap] How would you approach cleaning and preparing a large financial dataset in Python using pandas, given your current experience is mainly in Stata and Excel?
- [Gap] Can you describe a scenario where you would need to write a SQL query to extract transaction data for analysis, and how you would structure that query?
- [Strength] In your policy brief on the cash transfer scheme, what key findings did you highlight, and how did you ensure your written communication was clear for the state officials?
- [Strength] During your marketing internship, how did you use Excel to build weekly sales reports, and what specific metrics did you track across the four cities?
- [Behavioural] Tell me about a time when you had to present complex data findings to a non-technical audience; how did you prepare and what was the outcome?

## Data analyst x Meera: score 40 (PASS)

evidence valid ok, bullets honest ok, 5 interview questions ok, 'sql' judged missing ok, 'tableau' judged missing ok, 'statistic' judged met/partial ok, 'communication' judged met/partial ok

| Req | Need | Status | Evidence |
|---|---|---|---|
| 1 to 3 years of experience in an analytics role | must | met | Research Assistant, Centre for Example Policy Studies (Aug 2; Marketing Intern, Example Foods (May 2023 to Jul 2023) |
| Expert SQL | must | missing |  |
| Power BI or Tableau | must | missing |  |
| Statistics for experiments (hypothesis tests, confidence intervals) | must | partial | Cleaned household survey data for 12,000 families in Stata a; Ran regressions on the effect of a cash transfer scheme and  |
| Python or R for analysis | must | partial | Stata, Excel, basic Python, econometrics, report writing, pu |
| Strong stakeholder communication | must | met | Presented findings to a panel of 30 state officials |
| Experience in e-commerce or consumer apps | nice | missing |  |
| dbt or Airflow | nice | missing |  |
| Cohort and funnel analysis | nice | missing |  |

**Rewritten bullets**

- Cleaned household survey data for 12,000 families in Stata and Excel
  → Cleaned household survey data for 12,000 families using Stata and Excel
- Ran regressions on the effect of a cash transfer scheme and wrote a 20 page policy brief
  → Ran regressions on the effect of a cash transfer scheme and authored a 20‑page policy brief
- Presented findings to a panel of 30 state officials
  → Presented findings to a panel of 30 state officials
- Built weekly sales reports in Excel and tracked campaign results across 4 cities
  → Built weekly sales reports in Excel and tracked campaign results across 4 cities

**Interview questions**

- [Gap] How would you write a SQL query to find the top 5 cities with the highest average order value from a table of orders, and what indexes would you consider adding to improve performance?
- [Gap] Explain how you would design a hypothesis test to evaluate whether a new marketing campaign increased conversion rates, including the choice of test, significance level, and confidence interval interpretation.
- [Strength] In your role as Research Assistant, you presented findings to a panel of 30 state officials. Can you describe how you tailored your communication to non-technical stakeholders and what feedback you received?
- [Strength] During your internship at Example Foods, you built weekly sales reports in Excel and tracked campaign results across 4 cities. What specific Excel functions or techniques did you use to ensure data accuracy and how did you present the insights to the marketing team?
- [Behavioural] Tell me about a time when you had to manage conflicting priorities from multiple stakeholders. How did you handle the situation and what was the outcome?

## Data analyst x Aarav: score 27 (PASS)

evidence valid ok, bullets honest ok, 5 interview questions ok, 'sql' judged met/partial ok, 'tableau' judged missing/partial ok

| Req | Need | Status | Evidence |
|---|---|---|---|
| 1 to 3 years of experience in an analytics role | must | missing | Machine Learning Intern, FinPilot Analytics (Jun 2024 to Dec |
| Expert SQL | must | partial | Cleaned and joined repayment data in pandas and SQL (Postgre |
| Power BI or Tableau | must | missing |  |
| Statistics for experiments (hypothesis tests, confidence intervals) | must | missing |  |
| Python or R for analysis | must | met | Ran weekly lab sessions for 60 students and wrote auto-grade; Expense categoriser: fine-tuned a small text classifier on 8; Personal finance chatbot with tool calling over a budgeting  |
| Strong stakeholder communication | must | partial | Exposed the bot through a FastAPI service used by 15 interna |
| Experience in e-commerce or consumer apps | nice | missing |  |
| dbt or Airflow | nice | missing |  |
| Cohort and funnel analysis | nice | missing |  |

**Rewritten bullets**

- Wrote a test set of 120 questions and tracked answer accuracy, raising it from 61% to 83% by improving chunking
  → Raised answer accuracy from 61% to 83% by refining chunking in a document question answering bot for loan agreements *(check these added words are true: refining, document, answering, loan, agreements)*
- Exposed the bot through a FastAPI service used by 15 internal analysts
  → Exposed the bot through a FastAPI service adopted by 15 internal analysts
- Cleaned and joined repayment data in pandas and SQL (PostgreSQL) for a default risk dashboard
  → Cleaned and joined repayment data in pandas and PostgreSQL to build a default risk dashboard
- Expense categoriser: fine-tuned a small text classifier on 8,000 bank transactions (F1 0.91), deployed with Docker
  → Fine‑tuned a text classifier on 8,000 bank transactions (F1 0.91) and deployed it with Docker for expense categorisation

**Interview questions**

- [Gap] How would you approach writing complex SQL queries to extract and aggregate data from a large PostgreSQL database, and can you give an example of a challenging query you wrote?
- [Gap] Describe a time you designed and ran an A/B test or hypothesis test. What statistical methods did you use and how did you interpret the results?
- [Strength] In your internship at FinPilot Analytics, you improved the answer accuracy of a document QA bot from 61% to 83%. What specific data cleaning or feature engineering steps did you implement to achieve this?
- [Strength] You mentioned cleaning and joining repayment data in pandas and SQL for a default risk dashboard. Walk me through your data pipeline from raw data to the final dashboard metrics.
- [Behavioural] Tell me about a situation where you had to explain a complex technical solution to non-technical stakeholders. How did you ensure they understood and what was the outcome?

## Ranking and interview feedback

- stronger CV scores higher (AI engineer): ok
- strong answer scores higher: ok
- model answer invents no numbers: ok

Scores: {('AI engineer', 'Aarav'): 89, ('AI engineer', 'Meera'): 22, ('Data analyst', 'Meera'): 40, ('Data analyst', 'Aarav'): 27}

Weak answer scores {'SITUATION': 1, 'TASK': 1, 'ACTION': 1, 'RESULT': 1, 'CLARITY': 1}, strong answer scores {'SITUATION': 5, 'TASK': 5, 'ACTION': 4, 'RESULT': 5, 'CLARITY': 5}.

**Suggested version of the weak answer:**

> I worked on a bot [add: specific type, e.g., NLP chatbot]. The task was to improve its [add: specific metric, e.g., accuracy or response time]. I [add: specific action, e.g., fine-tuned the model or optimized the pipeline]. As a result, the bot became better [add: specific quantifiable result, e.g., reduced errors by 20%].
