[README.md](https://github.com/user-attachments/files/37053375/README.md)
# Amazon India Sales Dashboard

**Tool used:** Microsoft Excel (PivotTables, PivotCharts, slicers, formulas)

## 1. Project overview
This is a one-page management dashboard for a non-technical manager. It shows how sales and profit are doing, which categories and products drive them, how many orders are returned or cancelled, and how payment methods, fulfilment methods and states contribute. The brief was set by Sapphire IQ: Manoj prepares the dashboard for his manager, Ravi.

## 2. Dataset
- 10,000 orders and 13 columns, one row per order
- Order dates from 1 January 2024 to 30 August 2026
- 5 categories, 25 products, 10 states, 5 payment methods, 3 fulfilment methods
- Fields: order ID and date, category, product, quantity, unit price, discount, total sales, profit, payment method, fulfilment, order status, ship state

The original file is in `data/` and has not been edited.

## 3. Data preparation
Checks on the source file:
- No missing values, no duplicate rows, no duplicate Order_ID
- Order_Date was stored as text, so I converted it to a real date in the `Clean_Data` sheet
- Quantity, price, discount, sales and profit are numeric
- Quantity × Unit price × (1 − Discount) matches Total_Sales_INR on every row (within ₹0.01)

Fields added in `Clean_Data`:

| Field | Purpose |
|---|---|
| Year, Month_Year | Filtering and a trend that sorts by date |
| Is_Delivered, Is_Shipped, Is_Returned, Is_Cancelled | 1/0 flags for counting order status |
| Net_Sales_INR | Sales from delivered and shipped orders |
| Returned_Value_INR, Cancelled_Value_INR | Order value of returned and cancelled orders |
| Sales_Lakh, Profit_Lakh | Chart values in ₹ lakh (1 lakh = 1,00,000) |

**Returned and cancelled orders:** Total Sales includes all statuses, so it shows the value of everything ordered. The card below it also shows delivered + shipped sales (₹14.01 Cr). Returned and cancelled orders carry ₹0 profit in the source. Their order value is reported separately and is not treated as a refund amount.

## 4. KPI definitions
| KPI | Calculation | All-data value |
|---|---|---|
| Total Sales | SUM(Total_Sales_INR) | ₹15.58 Cr |
| Total Profit | SUM(Profit_INR) | ₹3.32 Cr |
| Total Orders | Count of Order_ID (all unique) | 10,000 |
| Units Sold | SUM(Quantity) | 24,926 |
| Average Order Value | Total Sales ÷ Total Orders | ₹15,579 |
| Profit Margin % | Total Profit ÷ Total Sales | 21.29% |
| Return Rate % | Returned Orders ÷ Total Orders | 4.85% |
| Cancellation Rate % | Cancelled Orders ÷ Total Orders | 5.00% |

Order status counts: 8,147 delivered, 868 shipped, 485 returned, 500 cancelled. The `Checks` sheet compares the full-data figures with values calculated separately from the source file.

## 5. Dashboard preview
![Dashboard](screenshots/dashboard.png)

## 6. Key findings
1. **Sales depend on one category.** Electronics & Mobiles gives ₹12.36 Cr, or 79.3% of sales. Its five products are the top five sellers, led by Laptop Backpack at ₹2.65 Cr. The sixth, Stainless Steel Dinner Set, is at ₹38.7 lakh. A stock or pricing problem in a few products would affect most of the revenue.
2. **2026 is ahead so far.** For January to August, sales were ₹3.89 Cr in 2024, ₹3.85 Cr in 2025 and ₹4.14 Cr in 2026. The 2026 figure is 7.5% above 2025, and profit is up 9.6%. July 2026 was the highest month in the data (₹64.4 lakh).
3. **About one order in ten is returned or cancelled.** These 985 orders are worth ₹1.56 Cr (10.0% of sales). Electronics accounts for 79% of that value, mainly because its products cost more. Its share of orders lost (9.9%) is the same as the business average.
4. **Three states give almost half of sales.** Maharashtra (19.0%), Karnataka (15.7%) and Delhi (14.4%) total 49.0%. Rajasthan and Kerala are each about 4%.
5. **Channels differ in size more than in margin.** UPI is 50.4% of sales and Amazon (FBA) is 69.0%. Seller Flex and Merchant (FBM) lose 11.2% and 10.9% of orders to returns or cancellations, against 9.3% for FBA. Margins are 21.8% for Seller Flex, 21.3% for FBA and 20.3% for FBM.

## 7. Recommendations
1. **Protect the top five electronics products.** Set stock alerts for them and test accessory bundles with other products, so that growth does not rest only on these five.
2. **Record why orders are returned or cancelled, starting with electronics.** The data has no reason field. High-value orders are the place to start: preventing one lost order in ten would keep roughly ₹15.6 lakh of order value over a period like this one (an estimate, assuming the lost orders are of average lost value).
3. **Review Seller Flex and FBM processes against FBA.** Compare dispatch time and packaging for a few products in each channel. The gap is under 2 percentage points and the data does not show its cause, so test before moving any volume.

## 8. How to use the dashboard
- Open `dashboard/Amazon_India_Dashboard.xlsx` in desktop Excel and go to the `Dashboard` sheet.
- Click a value in the Year, Category, Payment method, Fulfilment or State slicer. Hold Ctrl to pick several.
- The KPI cards and charts update together. Use the clear-filter icon on a slicer to reset it.
- The "Key takeaways" text at the bottom describes the full dataset and does not change.

## 9. Limitations
- 2026 data ends on 30 August, so compare it with January–August of earlier years, not full years.
- No refund, shipping, restocking or advertising costs, so the true cost of returns is unknown.
- No customer data or return and cancellation reasons.
- Shipped orders may still change status.
- State analysis covers only the 10 states in the file.
- The findings show patterns, not causes.
