# Expense Tracker

a terminal app to track daily expenses by category. expenses are saved to a csv file so nothing gets lost. the thing i'm most proud of is the bar chart — it draws a visual breakdown of spending right inside the terminal using just text characters.

## Features

- add an expense with date, amount, category, and an optional note
- view all saved expenses in a table
- monthly summary — see total spent and a breakdown per category
- text-based bar chart in the terminal (no libraries, just `#` characters)
- export all expenses to a separate csv file

## How to run

no extra libraries needed:

```
python tracker.py
```

## How the bar chart works

after showing the monthly breakdown it draws a bar for each category using `#` characters. the longest bar always belongs to the highest spending category and everything else is scaled relative to it.

it looks something like this:

```
-- bar chart --

Food            | ###########################  3200.0
Transport       | ##########  1100.0
Entertainment   | ######  650.0
Bills           | ######################  2500.0
```

## How data is saved

everything goes into `expenses.csv`. each row has the date, amount, category, and a note. you can also export a copy of the data to any csv filename you want — useful if you want to open it in excel or google sheets.

## What i learned building this

- reading and writing csv files with python's csv module
- using datetime to parse and filter dates by month and year
- how to scale numbers to draw a proportional bar chart
- formatting terminal output so columns line up properly using ljust

## What i want to add next

- filter expenses by category
- set a monthly budget and warn when you're close to it
- show spending trend across multiple months
