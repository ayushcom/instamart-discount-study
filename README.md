# Would Instamart users stay without discounts?

A small student project on Swiggy Instamart. I used a survey, app reviews and interviews to see who would keep ordering if discounts stopped.

*This is my own student project. It is not connected to Swiggy.*

## Why I picked this problem

Discounts were 29% of Instamart's order value in July–September 2026, up from 26% the quarter before. In the same period its adjusted EBITDA loss grew from ₹778 crore to ₹895 crore. The discount figure includes offers paid for by brands. ([Business Today, 26 Oct 2026](https://www.businesstoday.in/latest/corporate/story/swiggys-discount-dilemma-is-back-focus-on-growth-or-profitability-563694-2026-10-26))

## What I did

| Source | Size | How I used it |
| --- | --- | --- |
| Survey | 36 valid users | 46 people answered. I left out 10 who had not ordered in the last 3 months |
| Play Store reviews | 199 | About 40 for each star rating, sorted into 9 themes |
| Interviews | 6 users | Asked about their last order, abandoned carts and other apps |

I tagged the reviews myself and then compared my tags with Claude's. We agreed on 67% at first. Claude suggested final themes for the rest using clearer rules.

## What I found

![If discounts stopped](charts/if_discounts_stopped.svg)

- Only 5 of 36 users said they would order about the same. 21 said they would move most orders to another app.
- I expected people who want fast delivery to stay. Only 1 of 18 said so.
- 5 of the 6 people I interviewed clearly described ordering without an offer, mostly because they needed something soon.
- Price was the top review theme (27%).

![Review themes](charts/review_themes.svg)

## My suggestion

Don't stop discounts suddenly. First test free delivery in place of some discounts on ₹200–399 orders:

1. Split users at random into two groups. Group A keeps the discount. Group B gets free delivery that costs the same.
2. Run it for 4 weeks.
3. Move more discounts to free delivery only if Group B orders again at least as often and earns no less per order.

## Limits

- The survey is small, and 28 of the 36 users are students.
- Answers show what people say they would do, not what they did.
- I took equal numbers of reviews for each star rating, so the 27% is true for this set only.
- Interviewees were not asked directly what they would do if discounts stopped.

## Files

| File | What it is |
| --- | --- |
| `Instamart_Discount_Study.pdf` | The 13-slide presentation |
| `Instamart_Discount_Study_Report.docx` | The full project report, including how I used AI |
| `analysis.py` | Counts the themes, checks the match rate and makes the charts |
| `data/review_themes.csv` | Stars and themes for each review, without the review text |
| `data/survey_summary.csv` | Survey totals, with no individual answers |

## Run it

```bash
pip install pandas matplotlib
python analysis.py
```

## Tools

Jotform, spreadsheet, Python (pandas, matplotlib) and Claude. Claude helped plan the survey, tag reviews, write the Python script and draft the slides.

**Ayushya Kumar**, PGDM student, JAGSoM Bengaluru
