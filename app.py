from flask import Flask, render_template, request
import requests

app=Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
	api_data={}
	if request.method == "POST":
		COIN_NAME = request.form.get("coin","").lower()
		CURRENCY = request.form.get("currency","").lower()

		if not COIN_NAME or not CURRENCY:
			return render_template("index.html", data="Please enter both coin and currency.")
		
		url = f"https://api.coingecko.com/api/v3/simple/price?ids={COIN_NAME}&vs_currencies={CURRENCY}"
		response = requests.get(url)
		data = response.json()
		
		price=data.get(COIN_NAME,{}).get(CURRENCY)
		
		if price is not None:
			f_price=f"{price:,.2f}"
			api_data = {
				"Coin_Name": COIN_NAME.capitalize(),
				"Currency": CURRENCY.upper(),
				"Price": f_price
			}
		else:
			api_data={}
			
	return render_template("index.html", api_data=api_data)
    


if __name__=="__main__":
	app.run(debug=True)
    