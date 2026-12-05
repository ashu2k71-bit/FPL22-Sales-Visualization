
# FPL22: Sales Visualization

## Description
A Python program that visualizes sales data using Pandas, Matplotlib and Seaborn.

## How to Run

```bash
pip install pandas matplotlib seaborn
python main.py
```

## Sample Test Case 1

### Input
```text
5
Jan 1000
Feb 1500
Mar 1200
Apr 2000
May 1800
```

### Output
```text
Total Sales: 7500.00
Highest Sales: Apr 2000.00
```

## Sample Test Case 2: Tied Highest Sales

### Input
```text
4
A 500
B 800
C 800
D 300
```

### Output
```text
Total Sales: 2400.00
Highest Sales: B 800.00
```

## Sample Test Case 3: Decimal and Zero Sales

### Input
```text
3
X 0
Y 250.50
Z 149.75
```

### Output
```text
Total Sales: 400.25
Highest Sales: Y 250.50
```

## Generated Charts

Both submitted charts were generated using Sample Test Case 1.

### Line Chart
![Line Chart](sales_line.png)

### Bar Chart
![Bar Chart](sales_bar.png)
