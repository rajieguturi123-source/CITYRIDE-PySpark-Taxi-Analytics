\# CITYRIDE – Urban Taxi Trip Analytics



\## Project Overview

CITYRIDE is a PySpark-based data analytics project that analyzes NYC Yellow Taxi trip data for January 2025.



The project uses Apache Spark to process large-scale taxi trip records and identify travel patterns and useful business insights.



\## Objectives

\- Analyze total taxi trips.

\- Identify high-demand pickup locations.

\- Find popular pickup and drop-off routes.

\- Identify busy taxi hours.

\- Calculate average fare, trip distance, and trip duration.



\## Technologies Used

\- Python

\- Apache PySpark

\- Pandas

\- Matplotlib

\- Java

\- PowerShell

\- Visual Studio Code



\## Project Structure

```text

cityride\_pyspark/

├── data/

│   └── taxi\_zone\_lookup.csv

├── output/

│   ├── trip\_summary/

│   ├── top\_pickup\_locations/

│   ├── popular\_routes/

│   ├── busy\_taxi\_hours/

│   ├── top\_pickup\_locations.png

│   ├── popular\_routes.png

│   └── busy\_taxi\_hours.png

├── src/

│   ├── main.py

│   └── visualization.py

├── .gitignore

└── README.md

```



\## Key Results

\- Total trips analyzed: 3,475,226

\- Average fare: $17.08

\- Average trip distance: 5.86 miles

\- Average trip duration: 15.02 minutes

\- Peak taxi demand hour: 6 PM



\## How to Run



1\. Clone the repository.

2\. Install Python and Java.

3\. Create and activate a virtual environment.

4\. Install the required Python packages.

5\. Download the January 2025 NYC Yellow Taxi Parquet dataset from the NYC TLC website and place it in the `data/` folder.

6\. Run the analysis:



```bash

python src/main.py

```



7\. Generate visualizations:



```bash

python src/visualization.py

```



\## Dataset

Source: NYC Taxi and Limousine Commission (TLC) – Trip Record Data.



The large Parquet dataset is excluded from this repository. Download it separately before running the project.



\## Author

CITYRIDE – Urban Taxi Trip Analytics

