# Class 6 · Pandas for Data Manipulation

**Python · Pandas · Data analysis** | বাংলা visual revision guide

> আগে code দেখে output predict করো, তারপর saved output-এর সঙ্গে মিলিয়ে নাও। সব example supplied datasets দিয়ে run করা হয়েছে (Pandas 2.2.3)। Typography/dtype version অনুযায়ী বদলাতে পারে।

```text
Load → Inspect → Select → Clean → Aggregate → Merge → Time series → Share
```

**Run locally / Colab:** `pip install -r requirements.txt` (Colab-এ সাধারণত আগে থেকেই থাকে)। Class_6 directory-তে notebook খুলে Run all করো; `datasets/` folder একই directory-তে রাখো। Colab-এ folder upload বা repo clone করার পর সেই directory থেকে notebook run করো। Source data অপরিবর্তিত; generated sample files `outputs/`-এ তৈরি হবে।

**[Open the practice notebook](Class_6_Pandas_Visual_Notes.ipynb)** · **[Datasets](datasets/)**

## Contents

| Foundations | Applications |
|---|---|
| [01. Series and DataFrame](#01-series-and-dataframe) | [06. Merge and Join](#06-merge-and-join) |
| [02. Read and write files](#02-read-and-write-files) | [07. Time series](#07-time-series) |
| [03. Selection and filtering](#03-selection-and-filtering) | [08. Restaurant tips lab](#08-restaurant-tips-lab) |
| [04. Missing values](#04-missing-values) | [09. Optional real CO2 time series](#09-optional-real-co2-time-series) |
| [05. Aggregation and GroupBy](#05-aggregation-and-groupby) | [10. Practice and quick revision](#10-practice-and-quick-revision) |

**Code**

```python
from pathlib import Path
import pandas as pd
import numpy as np
DATA = Path("datasets")
OUT = Path("outputs")
OUT.mkdir(exist_ok=True)
print("Pandas:", pd.__version__)
print("Input files:", sorted(p.name for p in DATA.glob("*") if p.is_file()))
```

**Output**

```text
Pandas: 2.2.3
Input files: ['README.txt', 'mauna_loa_co2.csv', 'products.csv', 'restaurant_tips.csv', 'shop_data.xlsx', 'shop_orders.csv', 'shop_orders.json']
```

## 01. Series and DataFrame

### Series
একটি labeled 1D sequence: index label value-এর ঠিকানা, value হলো actual data।

| index | value |
|---|---:|
| Rafi | 78 |
| Nila | 92 |
| Maya | 85 |

Mean = (78+92+85)/3 = **85**।

**Code**

```python
marks = pd.Series([78, 92, 85], index=["Rafi", "Nila", "Maya"])
print(marks)
print("Average:", marks.mean())
print("Nila:", marks.loc["Nila"])
```

**Output**

```text
Rafi    78
Nila    92
Maya    85
dtype: int64
Average: 85.0
Nila: 92
```

### DataFrame
Dictionary key → column name; list → column values. Index 0,1,2 আলাদা row label।

| index | name | math | python |
|---:|---|---:|---:|
| 0 | Rafi | 78 | 85 |
| 1 | Nila | 92 | 88 |
| 2 | Maya | 85 | 90 |

3 rows × 3 data columns; index column count-এ আসে না।

**Code**

```python
students = pd.DataFrame({
    "name": ["Rafi", "Nila", "Maya"],
    "math": [78, 92, 85],
    "python": [85, 88, 90]
})
print(students)
```

**Output**

```text
   name  math  python
0  Rafi    78      85
1  Nila    92      88
2  Maya    85      90
```

### Inspect before calculating
| Expression | Prediction |
|---|---|
| shape | (rows, columns) |
| columns.tolist() | column names |
| dtypes | প্রতি column-এর datatype |
| head(2) | প্রথম 2 rows |

ভুল type হলে calculation ও filtering ভুল হতে পারে।

**Code**

```python
print(students.shape)
print(students.columns.tolist())
print(students.dtypes)
print(students.head(2))
```

**Output**

```text
(3, 3)
['name', 'math', 'python']
name      object
math       int64
python     int64
dtype: object
   name  math  python
0  Rafi    78      85
1  Nila    92      88
```

## 02. Read and write files

### Read CSV
`shop_orders.csv`: 12 synthetic order lines, 7 columns। quantity = units, price = BDT per unit।

| order_id | city | qty |
|---:|---|---:|
| 1001 | Dhaka | 2 |
| 1002 | Dhaka | 3 |
| 1003 | Chattogram | 1 |
| 1004 | Dhaka | 2 |

CSV header থেকে column name আসে; blank qty → NaN তাই qty float হতে পারে।

**Code**

```python
df = pd.read_csv(DATA / "shop_orders.csv")
print(df[["order_id", "city", "qty"]].head(4))
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
```

**Output**

```text
   order_id        city  qty
0      1001       Dhaka  2.0
1      1002       Dhaka  3.0
2      1003  Chattogram  1.0
3      1004       Dhaka  2.0
Shape: (12, 7)
Columns: ['order_id', 'date', 'product_id', 'city', 'qty', 'price', 'payment']
```

### Read Excel and JSON
| Format | Function | Key detail |
|---|---|---|
| CSV | read_csv | flat table |
| Excel | read_excel | choose sheet_name |
| JSON | read_json | records as objects |

Live class-এ যে Excel ও JSON load করানো হয়েছিল, এখানে সেটিই portable relative path দিয়ে করা হলো। `products` হলো lookup table, 5 products × 3 columns।

**Code**

```python
excel = pd.read_excel(DATA / "shop_data.xlsx", sheet_name="Orders")
products = pd.read_excel(DATA / "shop_data.xlsx", sheet_name="Products")
json_data = pd.read_json(DATA / "shop_orders.json")
print(excel.shape, json_data.shape)
print(products.head(2))
def normalize_dates(table):
    return table.assign(date=pd.to_datetime(table["date"]),
                        payment=table["payment"].astype("string"))
pd.testing.assert_frame_equal(normalize_dates(df), normalize_dates(excel), check_dtype=False)
pd.testing.assert_frame_equal(normalize_dates(df), normalize_dates(json_data), check_dtype=False)
print("CSV, Excel and JSON tables match after date normalization.")
```

**Output**

```text
(12, 7) (12, 7)
  product_id   product    category
0        P01  Notebook  Stationery
1        P02       Pen  Stationery
CSV, Excel and JSON tables match after date normalization.
```

### Write results
`index=False` automatic row index-কে নতুন data column হওয়া থেকে আটকায়। `orient="records"` → প্রতি row একটি JSON object।

```text
df.head(3) → sample.csv
           → sample.xlsx
           → sample.json
```
Output files input dataset overwrite করে না।

**Code**

```python
preview = df.head(3)
preview.to_csv(OUT / "sample.csv", index=False)
preview.to_excel(OUT / "sample.xlsx", index=False)
preview.to_json(OUT / "sample.json", orient="records")
print("Saved three files:", sorted(x.name for x in OUT.glob("sample.*")))
```

**Output**

```text
Saved three files: ['sample.csv', 'sample.json', 'sample.xlsx']
```

## 03. Selection and filtering

### One column vs multiple
`df["city"]` → Series, shape (12,)  
`df[["qty","price"]]` → DataFrame, shape (12,2)

Single brackets + string = 1D; nested brackets containing list = 2D।

**Code**

```python
print(df["city"].head(3))
print(df[["qty", "price"]].head(3))
print(type(df["city"]).__name__, type(df[["qty", "price"]]).__name__)
```

**Output**

```text
0         Dhaka
1         Dhaka
2    Chattogram
Name: city, dtype: object
   qty  price
0  2.0    100
1  3.0     50
2  1.0    100
Series DataFrame
```

### loc vs iloc
| | loc | iloc |
|---|---|---|
| row selection | labels | numeric positions |
| slice stop | inclusive | exclusive |
| columns | names | positions |

`loc[0:1, ["city","qty"]]` ও `iloc[0:2, [3,4]]` একই দুই rows নেয়, কারণ এই dataset-এ default index আছে।

**Code**

```python
print(df.loc[0:1, ["city", "qty"]])
print(df.iloc[0:2, [3, 4]])
```

**Output**

```text
    city  qty
0  Dhaka  2.0
1  Dhaka  3.0
    city  qty
0  Dhaka  2.0
1  Dhaka  3.0
```

### Boolean filtering
| Order | city == Dhaka | qty ≥ 3 | Keep? |
|---:|:---:|:---:|:---:|
| 1001 | ✓ | ✗ | ✗ |
| 1002 | ✓ | ✓ | ✓ |
| 1003 | ✗ | ✗ | ✗ |
| 1004 | ✓ | ✗ | ✗ |
| 1005 | ✗ | ✗ (NaN) | ✗ |

AND = `&`; OR = `|`; condition-এর চারপাশে parentheses। NaN quantity comparison pass করে না।

**Code**

```python
mask = df["city"] == "Dhaka"
print(mask.head(5).tolist())
big = df[(df["city"] == "Dhaka") & (df["qty"] >= 3)]
print(big[["order_id", "qty"]])
```

**Output**

```text
[True, True, False, True, False]
   order_id  qty
1      1002  3.0
5      1006  4.0
7      1008  3.0
9      1010  5.0
```

## 04. Missing values

### Detect
`isna()` → True/False প্রতি cell। `sum()` → True count।

| Order | Missing field |
|---:|---|
| 1004 | payment |
| 1005 | qty |

NaN মানে unknown, zero নয়।

**Code**

```python
print(df[["qty", "payment"]].isna().sum())
print(df.loc[df["qty"].isna(), ["order_id", "qty"]])
```

**Output**

```text
qty        1
payment    1
dtype: int64
   order_id  qty
4      1005  NaN
```

### Drop or fill
```text
12 raw rows
  ├─ qty unknown: drop 1 row (revenue cannot be calculated)
  └─ payment unknown: keep row, label Unknown
11 clean rows
```
`.copy()` original df অক্ষত রাখে। dropna(subset=...) শুধু ওই column চেক করে।

**Code**

```python
clean = df.dropna(subset=["qty"]).copy()
clean["payment"] = clean["payment"].fillna("Unknown")
print(len(df), len(clean))
print(clean.loc[3, "payment"])
print("Missing after clean:", clean.isna().sum().sum())
```

**Output**

```text
12 11
Unknown
Missing after clean: 0
```

### Simulation: missing quantity-এর প্রভাব
| Case | Values | Total |
|---|---|---:|
| Actual | 2,4,6,8 | 20 |
| Known | 2,NaN,6,8 | 16 |
| Zero fill | 2,0,6,8 | 16 |
| Median fill | 2,6,6,8 | 22 |

Median estimate actual value 4 নয়, তাই total ভুল হতে পারে।

**Code**

```python
sim = pd.Series([2, 4, 6, 8], dtype=float)
print("True total:", sim.sum())
sim.iloc[1] = np.nan
print("Known total:", sim.sum())
print("Zero fill:", sim.fillna(0).sum())
print("Median fill:", sim.fillna(sim.median()).sum())
```

**Output**

```text
True total: 20.0
Known total: 16.0
Zero fill: 16.0
Median fill: 22.0
```

## 05. Aggregation and GroupBy

### Revenue calculation
| qty | unit price | revenue |
|---:|---:|---:|
| 2 | 100 | 200 |
| 3 | 50 | 150 |
| 1 | 100 | 100 |

প্রতি row qty × price। 11 retained orders-এর total, mean ও maximum। Known total পুরো shop revenue-এর guarantee নয়।

**Code**

```python
clean["revenue"] = clean["qty"] * clean["price"]
print(clean[["qty", "price", "revenue"]].head(3))
print("Total:", clean["revenue"].sum())
print("Average:", clean["revenue"].mean())
print("Largest:", clean["revenue"].max())
```

**Output**

```text
   qty  price  revenue
0  2.0    100    200.0
1  3.0     50    150.0
2  1.0    100    100.0
Total: 2200.0
Average: 200.0
Largest: 320.0
```

### GroupBy: split → apply → combine
```text
11 orders
 ├─ Chattogram → sum =  260
 ├─ Dhaka      → sum = 1500
 └─ Sylhet     → sum =  440
                    = 2200 BDT
```
প্রতি city আলাদা group, sum() প্রতি group-এ এক total দেয়।

**Code**

```python
city_sales = clean.groupby("city")["revenue"].sum()
print(city_sales)
print("Highest revenue city:", city_sales.idxmax())
```

**Output**

```text
city
Chattogram     260.0
Dhaka         1500.0
Sylhet         440.0
Name: revenue, dtype: float64
Highest revenue city: Dhaka
```

| City | Revenue (BDT) | Relative revenue |
|---|---:|---|
| Chattogram | 260 | ██ |
| Dhaka | 1,500 | ███████████████ |
| Sylhet | 440 | ████ |

<details>
<summary>Chart code (optional)</summary>

```python
import matplotlib.pyplot as plt
ax = city_sales.plot.barh(color=["#75a7b8", "#146b91", "#75a7b8"], figsize=(6, 2.8))
ax.set_xlabel("Known revenue (BDT)")
ax.set_title("Revenue by city")
ax.bar_label(ax.containers[0], fmt="%.0f", padding=3)
ax.set_xlim(0, city_sales.max()*1.22)
plt.tight_layout()
plt.show()
```

</details>

## 06. Merge and Join

### Match on product_id
| Orders | product_id | Lookup name |
|---:|---|---|
| 1001 | P01 | Notebook |
| 1002 | P02 | Pen |
| 1009 | P99 | NaN (missing lookup) |

| merge type | keeps |
|---|---|
| inner | matched rows only |
| left | all left rows |
| right | all right rows |
| outer | both sides, missing values where no match |

Clean 11 rows; inner loses P99, left retains it। Duplicate keys থাকলে rows multiply হতে পারে; validate many_to_one protects against that।

**Code**

```python
inner = clean.merge(products, on="product_id", how="inner", validate="many_to_one")
joined = clean.merge(products, on="product_id", how="left", validate="many_to_one")
print("Inner rows:", len(inner))
print("Left rows:", len(joined))
missing = joined["product"].isna()
print(joined.loc[missing, "product_id"])
```

**Output**

```text
Inner rows: 10
Left rows: 11
7    P99
Name: product_id, dtype: object
```

### join() with index
`set_index("product_id")` → lookup key becomes index। `join(on="product_id")` সেই index-এ match করে। Left join-এর row count unchanged।

**Code**

```python
lookup = products.set_index("product_id")
via_join = clean.join(lookup, on="product_id", how="left", validate="many_to_one")
print(via_join[["product_id", "product"]].head(3))
print("Rows:", len(via_join))
```

**Output**

```text
  product_id   product
0        P01  Notebook
1        P02       Pen
2        P01  Notebook
Rows: 11
```

### Extra practice: outer, right and concat
Outer includes unmatched P99 from orders and unused P05 from catalog। concat rows জোড়া করে (key matching নয়)।

**Code**

```python
outer = clean.merge(products, on="product_id", how="outer", indicator=True, validate="many_to_one")
right = clean.merge(products, on="product_id", how="right", validate="many_to_one")
print("Right rows:", len(right))
print("Outer rows:", len(outer))
print(outer.loc[outer["_merge"] != "both", ["product_id", "_merge"]].to_string(index=False))
combined = pd.concat([df.head(2), df.tail(2)], ignore_index=True)
print("Concatenated order IDs:", combined["order_id"].tolist())
```

**Output**

```text
Right rows: 11
Outer rows: 12
product_id     _merge
       P05 right_only
       P99  left_only
Concatenated order IDs: [1001, 1002, 1011, 1012]
```

## 07. Time series

### Convert and filter dates
`to_datetime()` string → datetime; `between(a,b)` default-এ দুই endpoint include করে। Jan 2–4-এর known-qty orders select।

**Code**

```python
clean["date"] = pd.to_datetime(clean["date"])
print(clean["date"].dtype)
period = clean[clean["date"].between("2026-01-02", "2026-01-04")]
print(period[["date", "order_id"]])
```

**Output**

```text
datetime64[ns]
        date  order_id
2 2026-01-02      1003
3 2026-01-02      1004
5 2026-01-03      1006
6 2026-01-04      1007
7 2026-01-04      1008
```

### Resample daily
```text
order lines → set_index(date) → sort_index() → resample("D") → sum()
```
`min_count=1` কোনো দিন known observations না থাকলে NaN রাখবে, zero নয়।

**Code**

```python
daily = (clean.set_index("date").sort_index()["revenue"]
              .resample("D").sum(min_count=1))
print(daily.to_string())
print("Daily totals add to:", daily.sum())
```

**Output**

```text
date
2026-01-01    350.0
2026-01-02    260.0
2026-01-03    320.0
2026-01-04    540.0
2026-01-05    450.0
2026-01-06    160.0
2026-01-07    120.0
Freq: D
Daily totals add to: 2200.0
```

### Rolling 3-day mean
| Jan 1 | Jan 2 | Jan 3 | 3-day average |
|---:|---:|---:|---:|
| 350 | 260 | 320 | (350 + 260 + 320)/3 = 310 |

Jan 1 ও Jan 2-তে full window নেই → NaN। এটি forecast নয়, historical smoothing।

**Code**

```python
trend = daily.rolling(3).mean()
print(pd.DataFrame({"daily": daily, "rolling_3d": trend.round(2)}).to_string())
```

**Output**

```text
            daily  rolling_3d
date                         
2026-01-01  350.0         NaN
2026-01-02  260.0         NaN
2026-01-03  320.0      310.00
2026-01-04  540.0      373.33
2026-01-05  450.0      436.67
2026-01-06  160.0      383.33
2026-01-07  120.0      243.33
```

Daily pattern: `350 → 260 → 320 → 540 → 450 → 160 → 120`. Rolling average starts from Jan 3 and smooths the peak.

<details>
<summary>Chart code (optional)</summary>

```python
fig, ax = plt.subplots(figsize=(7, 3))
daily.plot(ax=ax, marker="o", label="Daily")
trend.plot(ax=ax, marker="s", label="3-day mean")
ax.set_ylabel("BDT")
ax.set_title("Daily known revenue and moving average")
ax.grid(alpha=.2)
ax.legend()
fig.autofmt_xdate()
plt.tight_layout()
plt.show()
```

</details>

## 08. Restaurant tips lab

Real historical sample: 244 bills, 7 columns, USD। Data source Bryant & Smith (1995), R datasets / Plotly Express। ব্যক্তিগত identifiers নেই। Sample-level inference only।

**Code**

```python
tips = pd.read_csv(DATA / "restaurant_tips.csv")
print(tips[["total_bill", "tip", "day"]].head(4))
print("Shape:", tips.shape)
print("Missing:", tips.isna().sum().sum())
```

**Output**

```text
   total_bill   tip  day
0       16.99  1.01  Sun
1       10.34  1.66  Sun
2       21.01  3.50  Sun
3       23.68  3.31  Sun
Shape: (244, 7)
Missing: 0
```

### Compare average tips by day
`groupby("day")["tip"].mean()` → day-wise averages; idxmax() → label of largest, not the value। Count bills using size() to understand sample sizes।

**Code**

```python
avg_tip = tips.groupby("day")["tip"].mean()
bill_count = tips.groupby("day").size()
print(avg_tip.round(2))
print("Highest:", avg_tip.idxmax())
print(pd.DataFrame({"bill_count": bill_count, "mean_tip": avg_tip.round(2)}).to_string())
```

**Output**

```text
day
Fri     2.73
Sat     2.99
Sun     3.26
Thur    2.77
Name: tip, dtype: float64
Highest: Sun
      bill_count  mean_tip
day                       
Fri           19      2.73
Sat           87      2.99
Sun           76      3.26
Thur          62      2.77
```

| Day | Mean tip (USD) | Visual |
|---|---:|---|
| Fri | 2.73 | ██████████████ |
| Sat | 2.99 | ███████████████ |
| Sun | **3.26** | ████████████████ |
| Thur | 2.77 | ██████████████ |

Sunday highest in this sample; not proof of a general trend.

<details>
<summary>Chart code (optional)</summary>

```python
ax = avg_tip.plot.bar(color=["#8bb7c4", "#8bb7c4", "#146b91", "#8bb7c4"], figsize=(6, 3), rot=0)
ax.set_ylabel("Mean tip (USD)")
ax.set_title("Average recorded tip by day")
ax.bar_label(ax.containers[0], fmt="%.2f", padding=3)
ax.set_ylim(0, 3.9)
plt.tight_layout()
plt.show()
```

</details>

## 09. Optional real CO2 time series

Use supplied weekly atmospheric CO₂ measurement data from Mauna Loa, statsmodels documentation. Blanks are missing readings, not zero. Monthly grouping uses the calendar month, ignores missing readings by default; month-start index `MS`।

```text
weekly readings (2284 rows) → parse date → monthly mean → trend
```

**Code**

```python
co2 = pd.read_csv(DATA / "mauna_loa_co2.csv")
co2["date"] = pd.to_datetime(co2["date"], format="%m/%d/%Y")
monthly = co2.set_index("date").sort_index()["co2_ppm"].resample("MS").mean()
print("Weekly rows:", len(co2))
print("Missing weekly CO2:", co2["co2_ppm"].isna().sum())
print("Monthly means (first 5):")
print(monthly.head(5).round(2).to_string())
print("Monthly mean count:", monthly.notna().sum())
```

**Output**

```text
Weekly rows: 2284
Missing weekly CO2: 59
Monthly means (first 5):
date
1958-03-01    316.10
1958-04-01    317.20
1958-05-01    317.43
1958-06-01       NaN
1958-07-01    315.62
Freq: MS
Monthly mean count: 521
```

Monthly means compress weekly values into fewer observations to visualize long-term change. Missing observations are not replaced with zero.

<details>
<summary>Chart code (optional)</summary>

```python
fig, ax = plt.subplots(figsize=(8, 3))
monthly.plot(ax=ax, color="#147690", linewidth=1)
ax.set_ylabel("CO₂ (ppm)")
ax.set_title("Mauna Loa monthly mean CO₂")
ax.grid(alpha=.2)
plt.tight_layout()
plt.show()
```

</details>

## 10. Practice and quick revision

### After-class practice
নিজে আগে predict করো, এরপর output দেখে মিলিয়ে নাও।

**Code**

```python
print("Sylhet orders:")
print(clean.loc[clean["city"] == "Sylhet", ["order_id", "qty", "revenue"]])
print("Mean revenue by city:")
print(clean.groupby("city")["revenue"].mean().round(2))
print("Unmatched IDs:")
print(outer.loc[outer["_merge"] != "both", ["product_id", "_merge"]].to_string(index=False))
print("Restaurant bills per day:")
print(tips.groupby("day").size())
```

**Output**

```text
Sylhet orders:
   order_id  qty  revenue
6      1007  2.0    240.0
8      1009  1.0    200.0
Mean revenue by city:
city
Chattogram    130.00
Dhaka         214.29
Sylhet        220.00
Name: revenue, dtype: float64
Unmatched IDs:
product_id     _merge
       P05 right_only
       P99  left_only
Restaurant bills per day:
day
Fri     19
Sat     87
Sun     76
Thur    62
dtype: int64
```

### Common traps
| Symptom | Cause / fix |
|---|---|
| KeyError | column spelling or label wrong; check df.columns |
| IndexError | iloc position out of bounds; inspect shape |
| Unexpected extra index column | save with index=False |
| Ambiguous truth value | use (condition1) & (condition2), not and/or |
| NaN total or wrong count | distinguish unknown from zero; use min_count when needed |
| Merge adds rows | duplicate lookup keys; validate many_to_one |
| Resample fails | dates must be datetime index; sort |

### Exit questions
1. loc vs iloc? → labels vs positions, slice stop inclusive vs exclusive.
2. Unknown quantity কেন 0 নয়? → value unrecorded; zero means known no units.
3. কোন merge সব orders রাখে? → left merge.
4. groupby city তারপর sum → প্রতি city একটি total।
5. rolling(3)-এর প্রথম 2 missing কেন? → full window নেই।

### Dataset attribution
- Shop orders and products are fictional teaching data; XLSX/JSON mirror the supplied tables.
- Restaurant tips: Bryant & Smith (1995); [Plotly Express](https://plotly.com/python-api-reference/generated/plotly.express.data.html), [R reshape tips](https://search.r-project.org/CRAN/refmans/reshape/html/tips.html).
- Mauna Loa CO₂: [statsmodels CO₂ dataset](https://www.statsmodels.org/stable/datasets/generated/co2.html); original dates/readings, blanks = missing.
- Study notes adapted from Shohoj Coding Class 6 lecture slides, companion notebook and live-class file-reading practice. Original slides and notebook copies are not republished.
