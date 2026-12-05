# Safar: Flight, Train & Bus Route Finder (DSA project)

A Flask web app that plans trips between Pakistani cities over a network of flights, trains and
coaches, **with timetables and travel classes**. The core graph algorithms are written **by hand**
(no networkx).

| You choose | Options |
|---|---|
| From / To | 35 cities. 7 small places have no routes of their own (see "Nearest big city") |
| Travel date and "Leave after" time | used by the timetable: every result shows real departure and arrival times |
| Travel by | any mix of flight, train, coach |
| Class | Economy, Premium or Business (mapped to each mode's own cabins, see below) |
| Sort by | earliest arrival, shortest travel time, lowest fare, fewest changes, balanced |
| Show | 1 to 5 routes (best route + alternatives) |
| Nearest big city | on/off: a place with no routes is replaced by the closest big city that has routes |

Pages: **Plan a trip** (`/`), results (`/search`), and a **Departures board** (`/timetable`) that lists
every departure from a city on a date, with all class fares and a one-click "Plan" button.

## Setup and run

```bash
pip install -r requirements.txt     # flask, pytest
python app.py                       # open http://127.0.0.1:5000
pytest -v                           # 91 tests
python tools/make_timetable.py      # only if you change routes.csv: regenerates timetable.csv
```

The map (Leaflet + CARTO/OpenStreetMap tiles) and the Barlow web font need internet. Offline the
page still works: the map shows a message and the font falls back to the system font.

## Project structure

```
route_finder/
  app.py               Flask routes: /, /search, /timetable, /api/route, /api/timetable, /api/cities
  graph.py             City, Edge, Route, Graph (adjacency list), CSV loader, Graph.with_costs()
  algorithms.py        Dijkstra, BFS, Yen's top-K, find_routes(), search_routes() (nearest big city)
  timetable.py         Timetable, schedule_route(), earliest_arrival() (time-dependent Dijkstra), yen_k_timed()
  fares.py             travel classes, fare multipliers, class tiers
  data/cities.csv      35 cities (coordinates, airports, stations)
  data/routes.csv      163 routes (31 flights, 34 trains, 98 coach routes)
  data/timetable.csv   1,067 scheduled departures (flight and train numbers, days of operation)
  data/fare_classes.csv  10 classes: 3 flight, 4 train, 3 coach
  tools/make_timetable.py  deterministic generator for timetable.csv
  templates/           base, _form, _macros, index, results, timetable (Jinja2)
  static/              style.css (design system), app.js (form), results.js (trip selection, map)
  tests/               test_algorithms.py (original 59) + test_timetable.py (32 new)
  images/              7 screenshots used in the README (see "Screenshots")
```

## Travel classes

| Search class | Flight | Train | Coach |
|---|---|---|---|
| Economy | Economy (base fare) | Economy (base fare) | Standard (base fare) |
| Premium | Premium Economy (x1.45) | AC Standard (x2.0) | Executive (x1.4) |
| Business | Business (x2.4) | AC Business (x2.8) | Business (x1.9) |
| extra | | AC Sleeper (x3.5, legs of 8 h or more) | |

`cost_pkr` in routes.csv is the base (lowest) fare. A class price is base x multiplier, rounded to
PKR 50. Every result leg lists the fare in **all** classes, with the chosen one highlighted.

**How classes reach the algorithms.** At start-up the app builds one copy of the graph per class
with `Graph.with_costs()` (fares already multiplied, O(E) each). A Business search simply runs the
unchanged algorithms on the Business graph, so "Lowest fare" is correct for the class you pick.

## Timetables

`timetable.csv` gives each directed edge its departures (`route_id, from, depart, days, number`).
Flights get numbers such as `PK-301`, trains `3UP` / `4DN` (northbound = UP); some flights to
Chitral, Turbat and Gwadar run only on certain weekdays.

* **Itinerary for every result.** `schedule_route()` takes the first departure of each leg that
  leaves after you can make the connection. Greedy is optimal because of the FIFO property
  (leaving later never gets you there earlier). The page shows clock times, "+1" for the next
  day, waiting time at each change, the other departures that day, and door-to-door time.
* **Minimum connection times:** 60 min flight to flight, 30 train to train, 20 coach to coach,
  and the existing 90 min (`TRANSFER_PENALTY_MIN`) whenever the mode changes. None at the start.
* **Earliest arrival** (`criterion=earliest`, the default) is a *time-dependent Dijkstra*: the edge
  weight is "wait for the next departure + ride time", which depends on when you reach the city.
  State is still `(city, last_mode)` because the connection time depends on how you arrived.
  Alternatives come from `yen_k_timed()`: Yen's algorithm where each spur search starts at the
  time the root arrives at the spur city. Alternatives are compared on links `(from, to, mode)`,
  so they differ in route or mode, not just in operator.

## How it works

* **Graph**: `dict[city] -> list[Edge]` (adjacency list). It is a *multigraph*: two cities can
  have several parallel edges (e.g. two Karachi-Lahore flights with different price/time).
  Every CSV row with `bidirectional=true` creates two directed edges.
* **Transfer penalty**: when two consecutive legs use different modes (any pair of flight, train,
  bus) the journey gets **+90 minutes** and no extra cost (`TRANSFER_PENALTY_MIN` in `graph.py`).
  Changing between two operators of the same mode costs nothing in this model.
* **Parallel edges are collapsed per search.** Several bus operators serve one pair of cities.
  For the chosen criterion only the best edge per (destination, mode) is used
  (`_candidate_edges` in `algorithms.py`), so alternatives differ in cities or modes instead of
  listing the same trip with three bus brands. This is exact, not an approximation.
* **Search state** is `(city, mode_of_last_leg)`, because whether the penalty applies depends on
  how you arrived. With 2 modes this only multiplies the state count by a constant.
* **Transfers** = number of legs - 1 (every intermediate stop where you change vehicle).

| Criterion | Algorithm |
|---|---|
| Earliest arrival (`earliest`) | time-dependent Dijkstra on the timetable, weight = arrival time, ties by fare |
| Cheapest (`cost`) | Dijkstra, min-heap, weight = PKR, ties broken by time |
| Fastest (`time`) | Dijkstra, min-heap, weight = minutes incl. penalty, ties by cost |
| Fewest transfers (`transfers`) | BFS level by level, ties by time then cost |
| Balanced (`balanced`) | Dijkstra with weight `alpha*PKR + beta*minutes + gamma*legs` (defaults 1, 15, 400) |
| Alternatives | Yen's algorithm on top of the chosen criterion |
| Nearest big city | linear scan with the haversine distance (`Graph.nearest_hub`), then the normal search |

### Nearest big city

A city is a *big city* if it has at least 500,000 people (`BIG_CITY_POPULATION`) **and** has routes.
With the option on, a place without routes (Charsadda, Shabqadar, Eminabad, ...) is replaced by the
nearest such city by straight-line distance, and the page says so ("Charsadda has no routes of its
own, so this search starts from Peshawar ... about 21 km away"). The trip between the place and its
big city is **not** part of the totals. With the option off, the error offers a one-click retry. To
make another place usable, add a row to `cities.csv` with its `lat`, `lng` and no routes.

## CSV formats (add your own data here)

`data/cities.csv`: one row per city. Required columns: `city, lat, lng`.
Optional: `population` (used to decide what a big city is), `admin_name, has_airport, airport_code,
has_train_station, in_network`.

`data/timetable.csv`: one row per departure: `route_id, from, depart (HH:MM), days (Daily or
"Mon Wed Fri"), number`. Every direction of every route needs at least one departure, otherwise the
app stops at start-up with the line number. Regenerate with `python tools/make_timetable.py`.

`data/fare_classes.csv`: `mode, code, name, tier (1-3, or 0 for an extra class), multiplier,
min_duration_min, perks` (perks separated by `;`). Each mode needs one class for tiers 1, 2 and 3.

`data/routes.csv`: one row per route.

| column | meaning |
|---|---|
| route_id | unique id, e.g. `R066` |
| source, destination | city names exactly as in `cities.csv` |
| mode | `flight`, `train` or `bus` |
| carrier, service | free text shown in the UI |
| cost_pkr | price in PKR (integer, >= 0) |
| duration_min | minutes (integer, > 0) |
| distance_km | kilometres (integer) |
| bidirectional | `true` = usable in both directions |

To add a route, append a row, restart the app. A wrong city name or mode stops the app at
start-up with the file name and line number of the bad row.

## JSON API

```
GET /api/route?source=Karachi&destination=Lahore&date=2026-12-24&time=08:00&fare_class=business&criterion=earliest
    date: YYYY-MM-DD (default today in Pakistan); time: HH:MM (default now, or 06:00 for later dates)
    fare_class: economy | premium | business; criterion: earliest | time | cost | transfers | balanced
    each route includes "itinerary" (depart/arrive minutes from 00:00 of the date) and per-leg
    depart, arrive, number, wait and "fares" in every class
GET /api/timetable?city=Lahore&date=2026-12-24&mode=train&to=Karachi
GET /api/route?source=Karachi&destination=Lahore&modes=train,bus&criterion=cost&k=3
    modes: flight / train / bus, comma-separated or repeated (default: all)
    nearby=1: use the nearest big city for places without routes
    optional for criterion=balanced: &alpha=1&beta=15&gamma=400
GET /api/cities
```
Errors return `{"ok": false, "error": "..."}` with status 400 (bad input) or 404 (no route).
For a place without routes the error also contains `suggestion` (its nearest big city and the
distance). Successful responses include `notices` when a place was replaced.

## Screenshots

All images live in the `images/` folder next to this file.

**1. Home page** with travel classes and the "Leaving Karachi next" board

![Home page](images/homepage.png)

**2. Karachi -> Peshawar**, Earliest arrival (itinerary, class fares, map)

![Karachi to Peshawar](images/karachi_to_peshawar.png)

**3. Lahore -> Karachi**, trains only, Business (overnight train with AC Sleeper option)

![Lahore to Karachi, Business train with sleeper](images/lahore_to_karachi_business_train_sleeper.png)

**4. Departures board** for Lahore

![Lahore departures board](images/lahore_departure_dashboard.png)

**5. Gwadar -> Lahore**, trains only (friendly "no route" message)

![No route found, Gwadar to Lahore](images/no_route_found_gwadar_to_lahore.png)

**6. Charsadda -> Lahore** with the nearest-big-city notice

![Charsadda to Lahore, nearest big city](images/charsadda_to_lahore_nearest_big_city_reference.png)

**7. Karachi -> Lahore**, Balanced, with weights visible

![Karachi to Lahore, Balanced with weights](images/karachi_to_lahore_with_weights.png)

## How the tests give confidence

`tests/test_algorithms.py` checks Dijkstra against an **independent Bellman-Ford** implementation for
every city pair (cost and time, three mode sets), plus hand-verified reference answers from the CSV.
`tests/test_timetable.py` checks earliest arrival against an independent brute force for every city
pair, hand-made schedules (mode-change buffer, next-day rollover, weekly flights), class fares, and
every page and API endpoint with a fixed clock.

## Data honesty note

Routes, timetables, flight and train numbers, prices, durations and carriers are **illustrative sample data** generated from real city
coordinates with simple distance formulas. They are not real timetables or fares.

---

Viva preparation (data structure choices, complexity, likely examiner questions) is in [VIVA_NOTES.md](VIVA_NOTES.md).