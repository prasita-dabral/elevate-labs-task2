# Superstore Sales and Profit Analysis

## Objective
Show how the business is performing and where it is losing money.

## Dataset
Sample Superstore: US retail orders, 2014–2017. One row is one product line in an order.
The cleaned file has 9,993 rows, 21 columns, 5,009 orders and 793 customers.

| Group | Columns |
|---|---|
| Order | row_id, order_id, order_date, ship_date, ship_mode |
| Customer | customer_id, customer_name, segment |
| Location | country, city, state, postal_code, region |
| Product | product_id, category, sub_category, product_name |
| Money | sales, quantity, discount (0.2 = 20%), profit |

## Files
- `superstore/Sample - Superstore.csv`: original data
- `superstore/clean_superstore.py`: cleaning script
- `superstore/superstore_cleaned.csv`: cleaned data
- `powerbi/measures.dax`: DAX formulas
- `powerbi/dashboard.png`: dashboard screenshot
- `powerbi/dashboard.pbix` : dashboard 

## Data cleaning
Run `pip install pandas`, then `python clean_superstore.py` from inside `superstore/`.

1. Read the file as cp1252 and saved it as UTF-8.
2. Renamed columns to lowercase with underscores.
3. Removed non-breaking, double and edge spaces from text.
4. Restored leading zeros in postal codes (449 rows).
5. Converted dates to yyyy-mm-dd.
6. Removed 1 repeated record (only row_id differed).

Negative profits were kept as real losses.

## Dashboard (Power BI)

### Purpose and audience
For a sales or store manager asking: how are we doing, are we growing, and where do we lose money?

### Layout (one page)
- Title across the top
- Sales, profit, orders and margin cards down the left
- Sales trend and discount charts on the top row
- Sub-category and state charts on the bottom row
- Region, category, year and segment slicers in the middle

### Why each visual
| Visual | Question it answers | What to look for |
|---|---|---|
| Cards | How big is the business? | Sales against margin |
| Line chart | Are we growing? | Trend and busy months |
| Sub-category bars | Which products lose money? | Bars below zero |
| Discount columns | How does profit vary with discount? | The over 20% group |
| State bars | Where do we do well or badly? | Loss-making states |

### Measures
| Name | Meaning |
|---|---|
| Total Sales | Sum of sales |
| Total Profit | Sum of profit |
| Profit Margin | Profit divided by sales |
| Total Orders | Count of unique order IDs |
| Discount Band | None, up to 20%, over 20% (a column) |

### Interactivity
- Slicers filter the page. Hold Ctrl to pick several values.
- Clicking a bar cross-filters or highlights other visuals.
- On the line chart, use "Expand all down one level" to see months.

### Design choices
- Totals at the top, trend in the middle, detail at the bottom.
- One main colour, with red only for losses.
- No 3D visuals or crowded pie charts.

### Checks
With no filters: sales about $2.30M, profit $286K, margin 12.5%, orders 5,009.
With Year = 2017: sales about $733K, profit about $93K.

### Setup
1. Load `superstore_cleaned.csv`, set `postal_code` to Text and name the table `Orders`.
2. Create the date table, measures and discount band from `measures.dax`.
3. Relate `Date[Date]` to `Orders[order_date]`.
4. Sort `Month` by `Month No`, and set both `Year` and `Month No` to "Don't summarize".

### Visuals
| Title | Visual | Fields |
|---|---|---|
| Total sales | Card | Total Sales |
| Total profit | Card | Total Profit |
| Profit margin | Card | Profit Margin |
| Total orders | Card | Total Orders |
| Monthly sales trend | Line chart | Year, Month; Total Sales |
| Profit by sub-category | Bar chart | sub_category; Total Profit |
| Profit by discount level | Column chart | Discount Band; Total Profit |
| Profit by state | Bar chart | state; Total Profit |

Slicers: Year, Region, Category, Segment.

## Key findings
These come from the cleaned data.
- Sales are about $2.30M and profit about $286K (12.5% margin).
- Furniture earns about $18K profit, against $122K for Office Supplies and $145K for Technology.
- Tables, Bookcases and Supplies lose money overall.
- Rows discounted above 20% lose about $135K in total.
- Sales dipped slightly in 2015, then grew. Profit rose every year.

## Recommendations to investigate
- Review discounts above 20%.
- Check pricing and discounting for Tables and Bookcases.

## Limitations
- The link between discounts and losses does not prove cause.
- 32 product IDs have more than one product name (left unchanged).
- The removed record could have been a genuine second order line.

## Dashboard screenshot
![Superstore dashboard](powerbi/dashboard.png)
[Download the Power BI report](powerbi/dashboard.pbix)