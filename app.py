from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "airline_billing_secret_key"

# Pricing configuration (Static for this example)
PRICING = {
    "Economy": 150.00,
    "Business": 450.00,
    "First Class!!": 800.00
}

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Capture form details
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        from_place = request.form.get("from_place")
        to_place = request.form.get("to_place")
        class_type = request.form.get("class_type")
        
        # Validate that locations are not the same
        if from_place.lower() == to_place.lower():
            flash("Departure and Destination cannot be the same!", "danger")
            return redirect(url_for("index"))
            
        # Calculate billing
        base_fare = PRICING.get(class_type, 150.00)
        tax = base_fare * 0.12     # 12% Tax
        service_fee = 25.00      # Flat service fee
        total_price = base_fare + tax + service_fee
        
        # Pass billing data to invoice page
        return render_template(
            "invoice.html",
            first_name=first_name,
            last_name=last_name,
            email=email,
            from_place=from_place,
            to_place=to_place,
            class_type=class_type,
            base_fare=base_fare,
            tax=tax,
            service_fee=service_fee,
            total_price=total_price
        )
        
    return render_template("booking_form.html")

if __name__ == "__main__":
    app.run(debug=True)
