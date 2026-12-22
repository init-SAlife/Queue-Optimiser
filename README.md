# Queue Optimiser

How many agents did a bank call centre need in each hour to answer 80% of callers within 20 seconds, and how many did it have?

**Answer:** on Sundays at 10:00, the busiest hour, the bank had about 8 agents but needed 10 to 11. Only 38% of answered callers got through within 20 seconds.

![Recording of the app](images/demo.gif)

## What I found

- The bank had too few agents in every hour of an average Sunday.
- Busy days need more. On a busy Sunday, 10:00 has 173 calls an hour instead of 142, and the bank would need 13 agents instead of 11.
- While customers were waiting, 1 to 2 agents were usually not on a call, so part of the waiting could be reduced without hiring.

![Agents needed and agents the bank had on an average Sunday](images/sunday_staffing.png)

## What I did

1. Cleaned about 444,000 real calls from 1999.
2. Measured the calls, service times and agents for each weekday and hour.
3. Used Erlang C, a queueing formula, and a simulation to find the agents needed.
4. Built an app to try different targets, busy days and numbers of agents.

## Run the app

```
pip install -r requirements.txt
python main.py
```

## Files

| File | What it is |
|---|---|
| `notebooks/queue_optimiser_short_version.ipynb` | the analysis, start here |
| `notebooks/queue_optimiser_full_version.ipynb` | the full process with every check |
| `main.py` | starts the app |
| `app.py` | the Streamlit app |
| `erlang.py` | the Erlang C functions |
| `build_database.py` | builds `bank.db`, the database the notebooks use |
| `data/staffing_plan.csv` | the results for each weekday and hour |

## Limitations

- The data doesn't list who was on shift, so I estimated the number of agents from their calls.
- Erlang C assumes nobody hangs up, so its staffing numbers are slightly high.
- The simulation was less accurate from 15:00 to 17:00.
- The main results are for an average day. The app has a busy-day option, which plans for the calls that 90% of days stay at or below.

## Data

The "Anonymous Bank" call centre dataset, from the [Technion SEELab](https://seelab.net.technion.ac.il/data/). The raw calls are not included here. You can download the 12 monthly files from the [University of Bern](https://www.math-stat.unibe.ch/studium/skripten_und_lehrmaterial/datensaetze_imsv/callcenter/index_ger.html).

To run the notebooks yourself:

1. Download the 12 files and put them in a folder called `raw`.
2. Run `python build_database.py`. It should save 444,448 calls to `bank.db`.
3. Open a notebook in Google Colab, upload `bank.db`, and choose **Runtime > Run all**.
