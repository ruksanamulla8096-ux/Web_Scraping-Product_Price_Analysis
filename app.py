from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
# Create Flask application
app = Flask(__name__)
# Load product dataset
df = pd.read_csv("products.csv")
# Create charts folder
os.makedirs("static/charts", exist_ok=True)
@app.route("/", methods=["GET", "POST"])
def home():
    product_data = pd.DataFrame()
    product_name = ""

    lowest_price = None
    average_price = None
    highest_rating = None
    message = ""

    if request.method == "POST":

        # Get product name from user
        product_name = request.form["product"].strip()

        # Search for entered product
        product_data = df[
            df["product"].str.contains(
                product_name,
                case=False,
                na=False,
                regex=False
            )
        ].copy()

        if not product_data.empty:

            # Convert data into NumPy arrays
            prices = product_data["price"].to_numpy()
            ratings = product_data["rating"].to_numpy()

            # Calculate product details
            lowest_price = np.min(prices)
            average_price = np.mean(prices)
            highest_rating = np.max(ratings)

            # Create price comparison graph
            plt.figure(figsize=(7, 4))

            plt.bar(
                product_data["website"],
                prices
            )

            plt.title("Product Price Comparison")
            plt.xlabel("Shopping Websites")
            plt.ylabel("Price (Rs.)")

            plt.tight_layout()

            plt.savefig(
                "static/charts/price_chart.png"
            )
            plt.close()
            # Create rating comparison graph
            plt.figure(figsize=(7, 4))
            plt.bar(
                product_data["website"],
                ratings
            )
            plt.title("Product Rating Comparison")
            plt.xlabel("Shopping Websites")
            plt.ylabel("Rating")
            plt.ylim(0, 5)
            plt.tight_layout()
            plt.savefig(
                "static/charts/rating_chart.png"
            )
            plt.close()
        else:
            message = "Product not found! Try another product."
    return render_template(
        "index.html",
        data=product_data.to_dict("records"),
        product=product_name,
        lowest=lowest_price,
        average=average_price,
        highest_rating=highest_rating,
        message=message
    )
# Run the application
if __name__ == "__main__":
    app.run(debug=True)
