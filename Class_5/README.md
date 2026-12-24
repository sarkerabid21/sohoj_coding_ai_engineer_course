# Class 5 · NumPy Fundamentals

**Python · NumPy · Data analysis**  
বাংলা visual revision notes | Code → Output → Reason

> **Study method:** আগে code দেখে output predict করো। তারপর output মিলিয়ে array shape ও axis বুঝে নাও।  
> Examples run with NumPy 2.3.5. Dataset-dependent outputs are identified separately.

## Contents

| Basics | Applications |
|---|---|
| [01. Lists vs arrays](#01-lists-vs-arrays) | [06. Random numbers](#06-random-numbers) |
| [02. Array creation](#02-array-creation) | [07. Reshaping](#07-reshaping) |
| [03. Indexing and slicing](#03-indexing-and-slicing) | [08. Dataset labs](#08-dataset-labs) |
| [04. Mathematics and axes](#04-mathematics-and-axes) | [09. Practice](#09-practice) |
| [05. Broadcasting](#05-broadcasting) | [10. Quick revision](#10-quick-revision) |

### How to predict any NumPy output

```text
INPUT  ──→  SHAPE / DTYPE  ──→  OPERATION / AXIS  ──→  RESULT
             (what?)            (how?)                 (shape + values)
```

Run the setup once:



**Code**

```python
import numpy as np
from pathlib import Path
print('NumPy:', np.__version__)
```

**Output**

```text
NumPy: 2.3.5
```

---

## 01. Lists vs arrays
| Expression | কাজ | ফলাফল |
|---|---|---|
| list + list | দুটি list জোড়া | ৬টি element |
| array + array | একই position-এ যোগ | ৩টি element |
| list * 2 | list repeat | ৬টি element |
| array * 2 | প্রতিটি value দ্বিগুণ | ৩টি element |
| array + 5 | প্রতিটি value-তে ৫ যোগ | ৩টি element |

**Visual:** `[10,20,30] + [10,20,30]` → list: `[10,20,30,10,20,30]`; ndarray: `[20,40,60]`।
**Predict:** array arithmetic করলে সাধারণত compatible input shape বজায় থাকে।

**Code**

```python
py = [10, 20, 30]
a = np.array(py)
print(py + py)
print(a + a)
print(py * 2)
print(a * 2)
print(a + 5)
```

**Output**

```text
[10, 20, 30, 10, 20, 30]
[20 40 60]
[10, 20, 30, 10, 20, 30]
[20 40 60]
[15 25 35]
```

### Vectorization
| Input | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| × 2 | 0 | 2 | 4 | 6 | 8 |

List comprehension-এ প্রতিটি element loop করে; NumPy এক expression-এ পুরো array-তে operation করে।

**Code**

```python
values = list(range(5))
print([v * 2 for v in values])
a = np.arange(5)
print(a * 2)
```

**Output**

```text
[0, 2, 4, 6, 8]
[0 2 4 6 8]
```

---

## 02. Array creation
Shape `(row, column)` মানে আগে row, পরে column।
| Constructor | Shape | কী ভরবে |
|---|---|---|
| array([2,4,6]) | (3,) | দেওয়া values |
| zeros((2,3)) | (2,3) | 0 |
| ones((2,3)) | (2,3) | 1 |
| full((2,2),7) | (2,2) | 7 |
| eye(3) | (3,3) | diagonal-এ 1, বাকি 0 |

**Code**

```python
print(np.array([2, 4, 6]))
print(np.zeros((2, 3), dtype=int))
print(np.ones((2, 3), dtype=int))
print(np.full((2, 2), 7))
print(np.eye(3, dtype=int))
```

**Output**

```text
[2 4 6]
[[0 0 0]
 [0 0 0]]
[[1 1 1]
 [1 1 1]]
[[7 7]
 [7 7]]
[[1 0 0]
 [0 1 0]
 [0 0 1]]
```

### arange বনাম linspace
`arange(0,10,2)`: **0 → 2 → 4 → 6 → 8** (stop 10 বাদ)।
`linspace(0,1,5)`: **0 → .25 → .5 → .75 → 1** (default-এ দুই endpoint-সহ ৫টি value; interval = (1−0)/(5−1))।

**Code**

```python
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))
print(np.arange(1, 11))
```

**Output**

```text
[0 2 4 6 8]
[0.   0.25 0.5  0.75 1.  ]
[ 1  2  3  4  5  6  7  8  9 10]
```

### Shape, ndim, size, dtype
| row / col | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 10 | 20 | 30 |
| 1 | 40 | 50 | 60 |

- ndim = 2 axes; shape = (2,3); size = 2×3 = 6।
- dtype হলো element-এর data type; integer-এর bit width environment অনুযায়ী বদলাতে পারে।
- astype(float) নতুন float array দেয়, shape একই।

**Code**

```python
m = np.array([[10, 20, 30],
              [40, 50, 60]])
print(m.ndim)
print(m.shape)
print(m.size)
print(m.dtype)
print(m.astype(float))
```

**Output**

```text
2
(2, 3)
6
int64
[[10. 20. 30.]
 [40. 50. 60.]]
```

---

## 03. Indexing and slicing
| Positive index | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Value | 10 | 20 | 30 | 40 | 50 |
| Negative index | -5 | -4 | -3 | -2 | -1 |

`start:stop:step` → start include, stop exclude। `::2` প্রতি দুই index; `::-1` reverse।

**Code**

```python
x = np.array([10, 20, 30, 40, 50])
print(x[0])
print(x[-1])
print(x[1:4])
print(x[::2])
print(x[::-1])
```

**Output**

```text
10
50
[20 30 40]
[10 30 50]
[50 40 30 20 10]
```

### 2D indexing
| row / column | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 10 | **20** | **30** |
| 1 | 40 | **50** | **60** |

`m[1,2]` row 1, col 2 → 60। `m[0,:]` পুরো row 0। `m[:,1]` পুরো col 1।
`m[:,1:3]` bold cells → shape (2,2)। এক integer index দিলে সেই axis কমে যায়; slice দিলে থাকে।

**Code**

```python
m = np.array([[10,20,30],
              [40,50,60]])
print(m[1, 2])
print(m[0, :])
print(m[:, 1])
print(m[:, 1:3])
```

**Output**

```text
60
[10 20 30]
[20 50]
[[20 30]
 [50 60]]
```

### Boolean mask & fancy indexing
| x | 10 | 20 | 30 | 40 | 50 |
|---|---:|---:|---:|---:|---:|
| x ≥ 30 | ✗ | ✗ | ✓ | ✓ | ✓ |
| 20 ≤ x ≤ 40 | ✗ | ✓ | ✓ | ✓ | ✗ |

Boolean mask কেবল True অবস্থানের values রাখে। Fancy indexing-এ সরাসরি index list দিতে হয়: 0,3,4।
**Trap:** conditions-এর চারপাশে parentheses এবং `&` / `|` ব্যবহার করো; Python `and/or` নয়।

**Code**

```python
x = np.array([10,20,30,40,50])
print(x >= 30)
print(x[x >= 30])
mask = (x >= 20) & (x <= 40)
print(x[mask])
print(x[[0, 3, 4]])
```

**Output**

```text
[False False  True  True  True]
[30 40 50]
[20 30 40]
[10 40 50]
```

### View বনাম copy
`a = [1,2,3,4]` → slice `a[1:3]` মূল memory share করে। view[0]=99 ⇒ original-এ index 1 বদলায়।
`.copy()` আলাদা memory ⇒ copy[0]=777 হলেও original বদলায় না।
| Step | original a | selected array |
|---|---|---|
| start | [1,2,3,4] | [2,3] |
| view edit | [1,99,3,4] | [99,3] |
| copy edit | [1,99,3,4] | [777,3] |

**Code**

```python
a = np.array([1, 2, 3, 4])
view = a[1:3]
view[0] = 99
print(a)
copy = a[1:3].copy()
copy[0] = 777
print(a)
```

**Output**

```text
[ 1 99  3  4]
[ 1 99  3  4]
```

---

## 04. Mathematics and axes
### Element-wise
| a | 2 | 4 | 6 |
|---|---:|---:|---:|
| b | 1 | 2 | 3 |
| a+b | 3 | 6 | 9 |
| a-b | 1 | 2 | 3 |
| a*b | 2 | 8 | 18 |
| a/b | 2.0 | 2.0 | 2.0 |
| a² | 4 | 16 | 36 |
| √a | ≈1.41 | 2 | ≈2.45 |

Square root-এর saved output-এ বেশি decimal দেখাতে পারে; PDF-এ rounded।

**Code**

```python
a = np.array([2, 4, 6])
b = np.array([1, 2, 3])
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** 2)
print(np.sqrt(a))
```

**Output**

```text
[3 6 9]
[1 2 3]
[ 2  8 18]
[2. 2. 2.]
[ 4 16 36]
[1.41421356 2.         2.44948974]
```

### Reduction ও axis
|  | col 0 | col 1 | col 2 | axis=1 → |
|---|---:|---:|---:|---:|
| row 0 | 10 | 20 | 30 | **60** |
| row 1 | 40 | 50 | 60 | **150** |
| axis=0 ↓ | **50** | **70** | **90** | 210 |

**মনে রাখো:** axis=0 → rows collapse, প্রতি column-এ ১টি output। axis=1 → columns collapse, প্রতি row-তে ১টি output। axis না দিলে সব values reduce হয়।

**Code**

```python
m = np.array([[10,20,30],
              [40,50,60]])
print(m.sum())
print(m.sum(axis=0))
print(m.sum(axis=1))
print(m.mean(axis=0))
```

**Output**

```text
210
[50 70 90]
[ 60 150]
[25. 35. 45.]
```

### Element-wise বনাম matrix multiplication
| A | | B | |
|---:|---:|---:|---:|
| 1 | 2 | 5 | 6 |
| 3 | 4 | 7 | 8 |

`A*B`: matching cell multiply: 1×5=5।  
`A@B`: row × column; result[0,0] = 1×5 + 2×7 = 19।
`(r,k) @ (k,c) → (r,c)`; inner dimensions match।

**Code**

```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A * B)
print(A @ B)
```

**Output**

```text
[[ 5 12]
 [21 32]]
[[19 22]
 [43 50]]
```

---

## 05. Broadcasting
Shapes **right থেকে left** compare: equal অথবা কোনো dimension 1 হতে হবে।
| Inputs | Alignment | Result |
|---|---|---|
| (2,3)+(3,) | (2,3)+(1,3) | (2,3) |
| (2,3)+(2,1) | column stretch | (2,3) |
| (2,3)+(2,) | last dim 3 vs 2 | ValueError |
| (7,4)*(4,) | (7,4)*(1,4) | (7,4) |

### Row vector
| Matrix | row vector repeated | Result |
|---|---|---|
| 10 20 30 | 1 2 3 | 11 22 33 |
| 40 50 60 | 1 2 3 | 41 52 63 |

**Code**

```python
m = np.array([[10,20,30],
              [40,50,60]])
row = np.array([1,2,3])
print(m + row)
```

**Output**

```text
[[11 22 33]
 [41 52 63]]
```

### Column vector
| Matrix | col repeated | Result |
|---|---|---|
| 10 20 30 | 100 100 100 | 110 120 130 |
| 40 50 60 | 200 200 200 | 240 250 260 |

`[1,2]` shape (2,) compatible নয়। reshape(2,1) দিলে row-wise scalar যোগ করা যায়: row 0-তে 1, row 1-তে 2।

**Code**

```python
m = np.array([[10,20,30],
              [40,50,60]])
col = np.array([[100], [200]])
print(m + col)
try:
    print(m + np.array([1, 2]))
except ValueError:
    print('ValueError: incompatible shapes (2, 3) and (2,)')
print(m + np.array([1, 2]).reshape(2, 1))
```

**Output**

```text
[[110 120 130]
 [240 250 260]]
ValueError: incompatible shapes (2, 3) and (2,)
[[11 21 31]
 [42 52 62]]
```

---

## 06. Random numbers
| Method | Meaning / prediction |
|---|---|
| default_rng(42) | reproducible generator |
| integers(1,7,size=10) | 10 integers, 1–6 inclusive |
| random((2,3)) | shape (2,3), [0,1) |
| normal(75,10,size=5) | 5 samples; distribution mean 75, std 10 |
| choice(...,2,replace=False) | 2 distinct selected IDs |

Exact random values seed ও generator state/call order-এর ওপর নির্ভর করে। Same seed দিয়ে same order-এ run করো।

**Code**

```python
rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=10))
print(rng.random((2, 3)))
print(rng.normal(75, 10, size=5))
print(rng.choice([101,102,103,104],
                 size=2, replace=False))
```

**Output**

```text
[1 5 4 3 3 6 1 5 2 1]
[[0.97562235 0.7611397  0.78606431]
 [0.12811363 0.45038594 0.37079802]]
[82.77791935 75.66030698 86.27241207 79.67509342 66.40707537]
[101 103]
```

### 1,000 dice rolls
`np.unique(dice, return_counts=True)` → প্রতিটি face ও তার frequency। মোট count=1000, average near 3.5। Bar height সমান হওয়াটা exact নয়, কারণ simulation।

**Code**

```python
rng = np.random.default_rng(7)
dice = rng.integers(1, 7, size=1000)
faces, counts = np.unique(dice, return_counts=True)
print(faces)
print(counts)
print(dice.mean())
print('Total:', counts.sum())
```

**Output**

```text
[1 2 3 4 5 6]
[157 163 164 160 176 180]
3.575
Total: 1000
```

### Dice frequency visualization

```text
Face  Count   Bar (≈ 10 rolls per block)
  1    157    ████████████████
  2    163    ████████████████
  3    164    ████████████████
  4    160    ████████████████
  5    176    ██████████████████
  6    180    ██████████████████
```

<details>
<summary>Optional Matplotlib chart code</summary>

```python
import matplotlib.pyplot as plt
plt.figure(figsize=(6,3))
plt.bar(faces, counts, color='#337e91', edgecolor='white')
plt.axhline(1000/6, color='#e98b41', linestyle='--', label='Expected: 1000/6')
plt.xticks(faces)
plt.xlabel('Dice face')
plt.ylabel('Frequency')
plt.title('1,000 seeded dice rolls')
plt.legend()
plt.tight_layout()
plt.show()
```

</details>

---

## 07. Reshaping
Shape বদলাতে element count অপরিবর্তিত: 12 = 3×4 = 2×6।
| (3,4) | | | |
|---:|---:|---:|---:|
| 1 | 2 | 3 | 4 |
| 5 | 6 | 7 | 8 |
| 9 | 10 | 11 | 12 |

| (2,6) | | | | | |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 3 | 4 | 5 | 6 |
| 7 | 8 | 9 | 10 | 11 | 12 |

`-1` missing dimension infer করে (12÷2=6)। `(5,3)` 15 slot দরকার, তাই error।

**Code**

```python
v = np.arange(1, 13)
print(v.reshape(3, 4))
print(v.reshape(2, -1))
try:
    print(v.reshape(5, 3))
except ValueError:
    print('ValueError: 12 elements cannot fit in 15 slots')
```

**Output**

```text
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]
[[ 1  2  3  4  5  6]
 [ 7  8  9 10 11 12]]
ValueError: 12 elements cannot fit in 15 slots
```

### Transpose, flatten, ravel
| Original 2×3 | After transpose 3×2 |
|---|---|
| 1 2 3 | 1 4 |
| 4 5 6 | 2 5 |
| | 3 6 |

Transpose row ↔ column। flatten ও ravel 1D result দেয়; flatten সবসময় copy, ravel possible হলে view।

**Code**

```python
m = np.arange(1, 7).reshape(2, 3)
print(m)
print(m.T)
print(m.flatten())
print(m.ravel())
```

**Output**

```text
[[1 2 3]
 [4 5 6]]
[[1 4]
 [2 5]
 [3 6]]
[1 2 3 4 5 6]
[1 2 3 4 5 6]
```

---

## 08. Dataset labs
PDF-এর সাথে চারটি CSV উল্লেখ করা আছে, কিন্তু upload করা PDF-তে full student ও sales data নেই;  Original files working directory-তে upload করলে নিচের cells নিজের data-তে কাজ করবে। নিচের **PDF expected output** যাচাইকৃত code execution নয়।
| CSV | raw shape | columns |
|---|---|---|
| student_scores.csv | (8,4) | ID + Math, Python, Statistics |
| daily_sales.csv | (7,5) | Day + four product quantities |
| product_prices.csv | (1,4) | prices |
| hourly_temperature.csv | (24,2) | hour + temperature |

### Load CSV (p.25)
skiprows=1 header বাদ দেয়, delimiter=',' কলাম আলাদা করে, dtype=int integer values, ndmin=2 অন্তত 2D।
PDF expected shape (8,4), first two rows:
```
[[101 78 85 82]
 [102 92 88 95]]
```

**Code**

```python
if Path("student_scores.csv").exists():
    student_data = np.loadtxt("student_scores.csv",
                              delimiter=",", skiprows=1, dtype=int, ndmin=2)
    print(student_data.shape)
    print(student_data[:2])
else:
    print("Upload student_scores.csv to run this cell.")
```

**Output (original CSV needed)**

```text
Upload student_scores.csv to run this cell.
```

### Lab A: Student marks (p.26)
`student_data (8,4)` → first col `ids (8,)`; remaining cols `scores (8,3)`।
| Operation | Result shape |
|---|---|
| scores.mean(axis=0) | (3,) one per subject |
| scores.mean(axis=1) | (8,) one per student |
| ids[student_avg >= 80] | 1D filtered IDs |
| student_avg.argmax() | index of max student average |

PDF expected outputs: subject averages ≈ [78.75, 80.62, 81.38]; qualifying IDs [101,102,104,107,108]; top student 107.

**Code**

```python
subjects = np.array(["Math", "Python", "Statistics"])
if Path("student_scores.csv").exists():
    ids = student_data[:, 0]
    scores = student_data[:, 1:]
    subject_avg = scores.mean(axis=0)
    student_avg = scores.mean(axis=1)
    print(subject_avg)
    print(ids[student_avg >= 80])
    print(ids[student_avg.argmax()])
else:
    print("Student file needed for exact calculations.")
```

**Output (original CSV needed)**

```text
Student file needed for exact calculations.
```

### Lab B: Sales revenue (p.27)
`units (7,4) * prices (4,) → revenue (7,4)`  
প্রতিটি day-তে প্রতিটি product-এর units × একই unit price। axis=1 → daily totals; axis=0 → product totals; no axis → weekly total।

PDF expected daily totals: [1830,2220,1815,2550,3100,1920,2580] BDT; product totals [8400,2325,2840,2450]; weekly 16015।

**Code**

```python
if Path("daily_sales.csv").exists() and Path("product_prices.csv").exists():
    sales_data = np.loadtxt("daily_sales.csv", delimiter=",", skiprows=1, ndmin=2)
    price_data = np.loadtxt("product_prices.csv", delimiter=",", skiprows=1, ndmin=2)
    units = sales_data[:, 1:]
    prices = price_data.ravel()
    revenue = units * prices
    print(revenue.sum(axis=1))
    print(revenue.sum(axis=0))
    print(revenue.sum())
else:
    print("Upload daily_sales.csv and product_prices.csv.")
```

**Output (original CSV needed)**

```text
Upload daily_sales.csv and product_prices.csv.
```

### Lab C: Temperature (p.28)
চারটি 6-hour block, 24 total. PDF-এ সব 24 temperatures দেখা যাচ্ছে; CSV পেলে load করবে, না হলে সেই exact slide values ব্যবহার করবে। hours 0–23।
`blocks.mean(axis=1)` 4টি block average; `temps.mean()` full-day average; Boolean mask দিয়ে max temperature-এর সব hour।

**Code**

```python
if Path("hourly_temperature.csv").exists():
    temp_data = np.loadtxt("hourly_temperature.csv", delimiter=",", skiprows=1, dtype=int, ndmin=2)
else:
    # All 24 temperature values are shown on PDF p.28; hours 0–23.
    temp_data = np.column_stack([np.arange(24), [
        24,23,23,22,22,23, 24,26,28,30,31,32,
        33,34,34,33,32,31, 29,28,27,26,25,24]])
hours = temp_data[:, 0]
temps = temp_data[:, 1]
blocks = temps.reshape(4, 6)
print(blocks)
print(blocks.mean(axis=1))
print(temps.mean())
print(hours[temps == temps.max()])
```

**Output**

```text
[[24 23 23 22 22 23]
 [24 26 28 30 31 32]
 [33 34 34 33 32 31]
 [29 28 27 26 25 24]]
[22.83333333 28.5        32.83333333 26.5       ]
27.666666666666668
[13 14]
```

### Temperature visualization

| Hours | Mean (°C) | Relative temperature |
|---|---:|---|
| 00–05 | 22.83 | ▂ Coolest |
| 06–11 | 28.50 | ▅ Warming |
| 12–17 | 32.83 | █ Warmest |
| 18–23 | 26.50 | ▄ Cooling |

Peak temperature: **34°C** at hours **13 and 14**.

<details>
<summary>Optional Matplotlib chart code</summary>

```python
plt.figure(figsize=(8,3))
plt.plot(hours, temps, marker='o', color='#337e91', linewidth=2)
for h in [5.5,11.5,17.5]:
    plt.axvline(h, color='#a5b5bd', linestyle='--', linewidth=1)
plt.scatter(hours[temps==temps.max()], temps[temps==temps.max()], color='#db602d', zorder=3, label='Hottest hours')
plt.xticks(np.arange(0,24,2))
plt.ylabel('Temperature (°C)')
plt.xlabel('Hour')
plt.title('24 hours grouped into four 6-hour blocks')
plt.grid(alpha=.20)
plt.legend()
plt.tight_layout()
plt.show()
```

</details>

---

## 09. Practice
Try first, then check. Exact student and sales outputs need original CSV.

| Task | Think before running |
|---|---|
| 3×4 matrix of 5s | constructor full((3,4),5) |
| Last two scores | negative slice -2: |
| Python marks ≥80 | column index 1; mask; count_nonzero |
| Highest subject mean | argmax → subject index |
| Increase prices 10% | multiply 1.10 then broadcast |
| 5×3 random marks | integers(50,101,size=(5,3)) |
| Temperature reshape 6×4 | 24 elements preserved |
| Center each score column | subtract column-wise mean; remaining column means ≈0 |

**Code**

```python
print(np.full((3, 4), 5))
if Path("student_scores.csv").exists():
    print(scores[-2:])
    print(np.count_nonzero(scores[:, 1] >= 80))
    print(subjects[subject_avg.argmax()])
    centered = scores - scores.mean(0)
    print(centered.mean(0))
else:
    print("Student data-dependent outputs: see expected results below.")
if Path("daily_sales.csv").exists() and Path("product_prices.csv").exists():
    print((units * (prices*1.10)).sum())
else:
    print("Sales data needed for the actual 10% price-rise result.")
```

**Output (original CSV needed)**

```text
[[5 5 5 5]
 [5 5 5 5]
 [5 5 5 5]]
Student data-dependent outputs: see expected results below.
Sales data needed for the actual 10% price-rise result.
```

**PDF expected:** last two scores [[96,94,92],[82,76,89]]; count 4; highest subject Statistics; new weekly revenue 17,616.5 BDT; centered means approximately [0,0,0] (floating-point residual possible).
  
Practice Q6 and Q7: নিজের prediction লিখে run করো। Q6 shape (5,3), each integer 50–100 inclusive; Q7 shape (6,4)।

**Code**

```python
# Additional practice examples (not code shown in the PDF answer-key slide)
rng = np.random.default_rng(42)
print(rng.integers(50, 101, size=(5, 3)))
print(temps.reshape(6, 4))
```

**Output**

```text
[[54 89 83]
 [72 72 93]
 [54 85 60]
 [54 76 99]
 [87 88 86]]
[[24 23 23 22]
 [22 23 24 26]
 [28 30 31 32]
 [33 34 34 33]
 [32 31 29 28]
 [27 26 25 24]]
```

---

## 10. Quick revision
| Error / symptom | Cause | Fix |
|---|---|---|
| IndexError | index out of bounds | shape দেখো; 0-based index |
| reshape ValueError | size mismatch | নতুন shape product = old size |
| broadcasting ValueError | trailing dimension incompatible | shapes compare; correct reshape |
| ambiguous truth value | array-এর সাথে and/or | parentheses এবং & / \| |
| original array changed | shared view | .copy() |
| unexpected float | division/astype | dtype inspect |
  
### Output prediction checklist
1. **Input**: shape/dtype/index লিখে ফেলো।
2. **Operation**: element-wise, reduction, reshape নাকি filter?
3. **Shape**: broadcasting right থেকে, reduction axis বাদ, reshape size same।
4. **Values**: ছোট matrix হলে হাতে প্রতি cell হিসাব করো।
5. **Sanity check**: total size, sum, max বা row/column counts মিলাও।

### Exit ticket (p.33)
- List repeat বনাম ndarray element-wise multiply? → [1,2,1,2] বনাম [2,4]।
- scores shape (8,3), mean(axis=0) → shape (3,)।
- (7,4) এবং (4,) কেন compatible? → last dims 4 match, leading 1 broadcasts to 7।
- 24 values → (5,5)? → না, 25 slots।

---

### Source and practice

Personal study notes based on Shohoj Coding's *NumPy Fundamentals* class tutorial. Illustrative tables, explanations and prediction tips are adapted for revision. For interactive practice, use the matching Colab/Jupyter notebook if available.

[Back to top](#class-5--numpy-fundamentals)
