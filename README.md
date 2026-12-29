# Amazon India Sales Dashboard

**Student:** Bhavya Kaushik | **Tool used:** Excel / Python / Julius AI

## 1. Project overview
This dashboard analyzes Amazon India sales, profitability, order fulfillment, and customer behavior to help management track business health, identify top-performing categories and regions, and reduce revenue loss from returns and cancellations.

## 2. Dataset
- **Size:** 10,000 orders (raw file: `data/Amazon Sales Data India.xlsx`)
- **Date range:** January 1, 2024 – August 30, 2026
- **Scope:** Overall performance & monthly trend, category/product breakdown, order status & returns, and payment/fulfillment/state performance.

## 3. Data preparation
- **Checks done:** Verified missing values, checked for duplicate order IDs, confirmed data types and original date range without altering source dates.
- **Fields created:** Month-Year, Order Status flags, Return/Cancellation rates.
- **How cancelled and returned orders were treated:** Included in recorded order values for overall gross sales tracking, while separately isolated in the Order Status section (985 affected orders, ₹1.56 Cr order value) to avoid overstating realized revenue.

## 4. KPI definitions
- **Total Sales** = Sum of recorded order values (`₹15.58 Cr`)
- **Total Profit** = Sum of recorded profit (`₹3.32 Cr`)
- **Profit Margin %** = `(Total Profit / Total Sales) × 100` (`21.29%`)
- **Average Order Value (AOV)** = `Total Sales / Total Unique Orders` (`₹15,578.99`)
- **Return Rate %** = `(Returned Orders / Total Unique Orders) × 100` (`4.85%`)
- **Cancellation Rate %** = `(Cancelled Orders / Total Unique Orders) × 100` (`5.00%`)

## 5. Dashboard preview
![Dashboard](screenshots/dashboard.png)

## 6. Key findings
1. **Category dominance:** Electronics & Mobiles drove **79.3%** of recorded sales (₹12.36 Cr), led by **Laptop Backpack** at ₹2.65 Cr.
2. **Peak month:** **July 2026** was the strongest month for both sales (₹64.44 lakh) and profit (₹13.29 lakh).
3. **Returns & cancellations impact:** Nearly **1 in 10 orders (9.85%)** were returned (485) or cancelled (500), putting **₹1.56 Cr** in order value at risk—with Electronics & Mobiles seeing the highest count (300 affected orders).
4. **Payment, fulfillment & geography:** **UPI** led payments with **50.4%** of sales, **Amazon (FBA)** handled **69.0%** of sales by value, and **Maharashtra** was the top state at **₹2.96 Cr**.

## 7. Recommendations
1. **Reduce Electronics returns & cancellations:** Audit top-returned SKUs in Electronics & Mobiles (300 affected orders) for packaging, quality, or listing mismatches to recover part of the ₹1.56 Cr affected value.
2. **Double down on FBA & UPI promotions:** Since FBA drives 69.0% of sales and UPI drives 50.4%, prioritize fast-delivery FBA stock and UPI cashback offers in top states like Maharashtra, Karnataka, and Delhi.
3. **Replicate July 2026 drivers:** Analyze the pricing, inventory, and promotional mix behind July 2026's peak (₹64.44 lakh) to boost slower months.

## 8. How to use the dashboard
- Use the slicers/filters for **Year, Month, Category, Order Status, Payment Method, Fulfillment, Ship State, and Product** to dynamically filter KPIs and charts.
- Click **Reset All Filters** to return to the full dataset view.
## Interactive Dashboard Link
- You can also explore the live interactive dashboard here: [View Interactive Dashboard]https://solstice-twist-ib4.julius.site?utm_source=shared_artifact&ref=32SN96BPN4YS
## 9. Limitations
- August 2026 data ends on August 30 (incomplete final day).
- Recorded sales and profit include returned and cancelled orders rather than net realized accounting revenue.
- Unit totals count units ordered, not net units delivered.
