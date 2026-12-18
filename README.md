# Python Practice

My Python fundamentals exercises and mock interview preparation. The notebooks show the examples I worked through, with code cells and saved outputs.

## Jupyter notebooks

| File | Topics |
| --- | --- |
| [10aug.ipynb](10aug.ipynb) | Comparison operators, user input, conditional statements, and logical operators |
| [12aug.ipynb](12aug.ipynb) | Number sign, even-or-odd checks, and FizzBuzz |
| [13aug.ipynb](13aug.ipynb) | Conditional statements through login and employee bonus eligibility exercises |
| [13aug_task1.ipynb](13aug_task1.ipynb) | String basics, indexing, and slicing |
| [13aug_task2.ipynb](13aug_task2.ipynb) | String concatenation, length, indexing, slicing, and reconstruction |
| [Aug17.ipynb](Aug17.ipynb) | String slicing exercises, masking digits, and parsing error codes |
| [integer.ipynb](datatypes/integer.ipynb) | Digit extraction, string indexing and slicing, searching, and common string methods |
| [List practice walkthrough](datatypes/list-practice.md) · [Notebook](datatypes/list.ipynb) | Indexing and slicing, mutability, adding items, sorting, and reversing |
| [functions.ipynb](functions.ipynb) | Function calls and return values, arguments, scope, lambdas, recursion, function composition, higher-order functions, nested functions, and closures |

In `12aug.ipynb`, the number-sign exercise classifies integers as negative, zero, or positive, with saved examples for `-4`, `0`, and `4`. FizzBuzz checks divisibility by both 3 and 5 first (`15 → fizzbuzz`), then by 3 only (`9 → fizz`) or 5 only (`10 → buzz`). It prints the input number if neither divisor applies (`56 → 56`). Zero is divisible by both and prints `fizzbuzz`.

In `datatypes/integer.ipynb`, the phone cleanup example uses `strip()`, `removeprefix("+91")`, and `replace("-", "")` to turn `"  +91-00000-00000  "` into `"0000000000"`, preserving leading zeros. The name example uses `split()`, `join()`, and `title()` to collapse uneven whitespace and produce `Vishal Kumar Katkade`.

In `functions.ipynb`, the composition example shows how call order changes the result. Adding one to `5` and then doubling gives `12`. Doubling first and then adding one gives `11`.

The fixed-width error ID example at the end of `Aug17.ipynb` slices `ERR20260817DB0456` into `ERR`, `20260817`, `DB`, and `0456`. The final field stays a string so its leading zero is preserved.

See the [Data Types README](datatypes/README.md) for the notebooks in that folder.

## Python scripts

| File | Topics |
| --- | --- |
| [4aug.py](4aug.py) | Variables, printing values, and using `type()` and `id()` |
| [5aug.py](5aug.py) | Storing values in variables and printing a sample ID card |
| [5aug_task2.py](5aug_task2.py) | Built-in data types and inspecting them with `type()` |
| [5aug_task3.py](5aug_task3.py) | Inspecting object identity with `id()` |
| [6aug_task1.py](6aug_task1.py) | Collecting input and printing an ID card |
| [6aug_task2.py](6aug_task2.py) | Collecting passenger and trip details and printing a boarding pass |
| [inventory_practice.py](inventory_practice.py) | Stock checks, dictionary loops, running totals, Boolean returns, `*args`, keyword-only arguments, and `**kwargs` |

Run `python inventory_practice.py` from the repository folder. With five pens in stock, orders of 3 and 5 can ship and an order of 7 cannot. The restock list includes items below the threshold, so an item with exactly three units is excluded at a threshold of three. `low_stock_total(5, 20, 8, 50, 3, 10)` adds the quantities strictly below 10 and returns `16`. With no arguments it returns `0`. Pass a keyword-only `limit` to change the cutoff. For example, `low_stock_total(5, 20, 8, 50, 3, 10, limit=5)` returns `3` because the quantity of exactly `5` is excluded.

## View and run the exercises

Open a notebook in GitHub’s **Preview** tab to see its cells and saved outputs, or open it in VS Code or Jupyter to run the exercises. Run scripts from the repository folder with Python, for example `python 4aug.py`.

Practicing Python fundamentals in the AI era helps me choose the right approach, understand AI-generated code, and verify that it works.
