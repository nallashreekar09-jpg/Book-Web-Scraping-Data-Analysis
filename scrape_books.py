import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment


# ============================================================
# 1. WEB SCRAPING
# ============================================================

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

book_data = []

print("=" * 60)
print("              BOOK WEB SCRAPER")
print("=" * 60)

# Scrape 5 pages = 100 books
for page in range(1, 6):

    url = base_url.format(page)

    print(f"\nScraping page {page}...")

    response = requests.get(url, timeout=20)

    print("Website Status Code:", response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all(
        "article",
        class_="product_pod"
    )

    print("Books found:", len(books))

    for book in books:

        # Book Title
        title = book.h3.a["title"]

        # Book Price
        price = book.find(
            "p",
            class_="price_color"
        ).text.strip()

        # Availability
        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        # Rating
        rating = book.find(
            "p",
            class_="star-rating"
        )

        rating_value = rating.get("class")[1]

        # Store data
        book_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating_value
        })


# ============================================================
# 2. CREATE DATAFRAME
# ============================================================

df = pd.DataFrame(book_data)

print("\n" + "=" * 60)
print("SCRAPING COMPLETED")
print("=" * 60)

print("Total Books:", len(df))


# ============================================================
# 3. CLEAN PRICE DATA
# ============================================================

df["Price"] = (
    df["Price"]
    .str.replace(r"[^0-9.]", "", regex=True)
    .astype(float)
)


# ============================================================
# 4. CONVERT RATING TO NUMBERS
# ============================================================

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_map)


# ============================================================
# 5. CREATE PRICE CATEGORY
# ============================================================

def price_category(price):

    if price < 20:
        return "Budget"

    elif price <= 40:
        return "Moderate"

    else:
        return "Expensive"


df["Price Category"] = df["Price"].apply(
    price_category
)


# ============================================================
# 6. SAVE CSV
# ============================================================

df.to_csv(
    "books_dataset.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCSV file created: books_dataset.csv")


# ============================================================
# 7. DATASET INFORMATION
# ============================================================

print("\n" + "=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

df.info()

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Data Types:")
print(df.dtypes)

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


# ============================================================
# 8. PRICE ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("PRICE ANALYSIS")
print("=" * 60)

average_price = df["Price"].mean()
minimum_price = df["Price"].min()
maximum_price = df["Price"].max()

print(
    "Average Price:",
    round(average_price, 2)
)

print(
    "Cheapest Book Price:",
    minimum_price
)

print(
    "Most Expensive Book Price:",
    maximum_price
)


# ============================================================
# 9. PRICE CATEGORY ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("PRICE CATEGORY ANALYSIS")
print("=" * 60)

price_counts = (
    df["Price Category"]
    .value_counts()
)

for category, count in price_counts.items():

    print(
        f"{category}: {count} books"
    )


# ============================================================
# 10. CHEAPEST BOOK
# ============================================================

cheapest_book = df.loc[
    df["Price"].idxmin()
]

print("\n--- CHEAPEST BOOK ---")

print(
    "Title:",
    cheapest_book["Title"]
)

print(
    "Price:",
    cheapest_book["Price"]
)


# ============================================================
# 11. MOST EXPENSIVE BOOK
# ============================================================

expensive_book = df.loc[
    df["Price"].idxmax()
]

print("\n--- MOST EXPENSIVE BOOK ---")

print(
    "Title:",
    expensive_book["Title"]
)

print(
    "Price:",
    expensive_book["Price"]
)


# ============================================================
# 12. RATING ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("RATING ANALYSIS")
print("=" * 60)

average_rating = df["Rating"].mean()

print(
    "Average Rating:",
    round(average_rating, 2)
)


# ============================================================
# 13. RATING DISTRIBUTION
# ============================================================

print("\n--- RATING DISTRIBUTION ---")

rating_counts = (
    df["Rating"]
    .value_counts()
    .sort_index()
)

for rating, count in rating_counts.items():

    print(
        f"Rating {rating}: {count} books"
    )


# ============================================================
# 14. RATING DISTRIBUTION CHART
# ============================================================

plt.figure(
    figsize=(8, 5)
)

plt.bar(
    rating_counts.index,
    rating_counts.values
)

plt.title(
    "Book Rating Distribution"
)

plt.xlabel(
    "Rating"
)

plt.ylabel(
    "Number of Books"
)

plt.xticks(
    [1, 2, 3, 4, 5]
)

plt.tight_layout()

plt.savefig(
    "rating_distribution.png",
    dpi=300
)

plt.close()

print(
    "\nRating chart created: rating_distribution.png"
)


# ============================================================
# 15. BOOK PRICE CHART
# ============================================================

plt.figure(
    figsize=(12, 6)
)

plt.bar(
    range(len(df)),
    df["Price"]
)

plt.title(
    "Book Prices"
)

plt.xlabel(
    "Book Number"
)

plt.ylabel(
    "Price (£)"
)

plt.tight_layout()

plt.savefig(
    "book_prices.png",
    dpi=300
)

plt.close()

print(
    "Price chart created: book_prices.png"
)


# ============================================================
# 16. PRICE CATEGORY CHART
# ============================================================

plt.figure(
    figsize=(8, 5)
)

plt.bar(
    price_counts.index,
    price_counts.values
)

plt.title(
    "Books by Price Category"
)

plt.xlabel(
    "Price Category"
)

plt.ylabel(
    "Number of Books"
)

plt.tight_layout()

plt.savefig(
    "price_categories.png",
    dpi=300
)

plt.close()

print(
    "Price category chart created: price_categories.png"
)


# ============================================================
# 17. HIGHEST RATED BOOKS
# ============================================================

highest_rating = df["Rating"].max()

top_books = df[
    df["Rating"] == highest_rating
]

print("\n" + "=" * 60)
print("HIGHEST RATED BOOKS")
print("=" * 60)

for _, book in top_books.iterrows():

    print(
        f"- {book['Title']} "
        f"({book['Rating']}/5)"
    )


# ============================================================
# 18. TOP 5 RATED BOOKS
# ============================================================

top_5_books = (
    df.sort_values(
        by="Rating",
        ascending=False
    )
    .head(5)
)

print("\n" + "=" * 60)
print("TOP 5 RATED BOOKS")
print("=" * 60)

print(
    top_5_books[
        ["Title", "Price", "Rating"]
    ]
)


# ============================================================
# 19. CREATE EXCEL FILE
# ============================================================

excel_file = "books_analysis.xlsx"

df.to_excel(
    excel_file,
    index=False,
    sheet_name="Book Data"
)


# ============================================================
# 20. FORMAT BOOK DATA SHEET
# ============================================================

workbook = load_workbook(
    excel_file
)

worksheet = workbook[
    "Book Data"
]

# Bold headers
for cell in worksheet[1]:

    cell.font = Font(
        bold=True
    )

    cell.alignment = Alignment(
        horizontal="center"
    )


# Column widths
worksheet.column_dimensions[
    "A"
].width = 55

worksheet.column_dimensions[
    "B"
].width = 15

worksheet.column_dimensions[
    "C"
].width = 20

worksheet.column_dimensions[
    "D"
].width = 12

worksheet.column_dimensions[
    "E"
].width = 18


# ============================================================
# 21. CREATE ANALYSIS SUMMARY SHEET
# ============================================================

if "Analysis Summary" in workbook.sheetnames:

    del workbook[
        "Analysis Summary"
    ]


summary = workbook.create_sheet(
    "Analysis Summary"
)


summary["A1"] = (
    "BOOK DATA ANALYSIS SUMMARY"
)

summary["A1"].font = Font(
    bold=True,
    size=16
)

summary["A1"].alignment = Alignment(
    horizontal="center"
)

summary.merge_cells(
    "A1:B1"
)


# Headers
summary["A3"] = "Metric"
summary["B3"] = "Value"

summary["A3"].font = Font(
    bold=True
)

summary["B3"].font = Font(
    bold=True
)


# Values
summary["A4"] = "Total Books"
summary["B4"] = len(df)

summary["A5"] = "Average Price"
summary["B5"] = round(
    df["Price"].mean(),
    2
)

summary["A6"] = "Minimum Price"
summary["B6"] = round(
    df["Price"].min(),
    2
)

summary["A7"] = "Maximum Price"
summary["B7"] = round(
    df["Price"].max(),
    2
)

summary["A8"] = "Average Rating"
summary["B8"] = round(
    df["Rating"].mean(),
    2
)

summary["A9"] = "Highest Rating"
summary["B9"] = df["Rating"].max()

summary["A10"] = "Budget Books"
summary["B10"] = price_counts.get(
    "Budget",
    0
)

summary["A11"] = "Moderate Books"
summary["B11"] = price_counts.get(
    "Moderate",
    0
)

summary["A12"] = "Expensive Books"
summary["B12"] = price_counts.get(
    "Expensive",
    0
)


summary.column_dimensions[
    "A"
].width = 25

summary.column_dimensions[
    "B"
].width = 20


# ============================================================
# 22. CREATE TOP RATED BOOKS SHEET
# ============================================================

if "Top Rated Books" in workbook.sheetnames:

    del workbook[
        "Top Rated Books"
    ]


top_sheet = workbook.create_sheet(
    "Top Rated Books"
)


headers = [
    "Title",
    "Price",
    "Rating"
]

for column, header in enumerate(
    headers,
    start=1
):

    cell = top_sheet.cell(
        row=1,
        column=column
    )

    cell.value = header

    cell.font = Font(
        bold=True
    )


for row_index, (_, book) in enumerate(
    top_5_books.iterrows(),
    start=2
):

    top_sheet.cell(
        row=row_index,
        column=1
    ).value = book["Title"]

    top_sheet.cell(
        row=row_index,
        column=2
    ).value = book["Price"]

    top_sheet.cell(
        row=row_index,
        column=3
    ).value = book["Rating"]


top_sheet.column_dimensions[
    "A"
].width = 55

top_sheet.column_dimensions[
    "B"
].width = 15

top_sheet.column_dimensions[
    "C"
].width = 12


# ============================================================
# 23. SAVE EXCEL REPORT
# ============================================================

workbook.save(
    excel_file
)


# ============================================================
# 24. FINAL SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("EXCEL REPORT CREATED SUCCESSFULLY")
print("=" * 60)

print(
    "File:",
    excel_file
)

print("\nExcel sheets:")

print("- Book Data")
print("- Analysis Summary")
print("- Top Rated Books")

print("\nFiles created:")

print("- books_dataset.csv")
print("- books_analysis.xlsx")
print("- rating_distribution.png")
print("- book_prices.png")
print("- price_categories.png")

print("\n" + "=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY!")
print("=" * 60)