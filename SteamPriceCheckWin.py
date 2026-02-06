import tkinter as tk
import requests

# Window
window = tk.Tk()

window.title("Steam Game Price Checker")

window.geometry("1000x600")


# Logic
def CheckSteam():
    APP_ID = IDEntry.get()

    # URL Handles
    url = f"https://store.steampowered.com/api/appdetails?appids={APP_ID}&cc=us&l=en"
    response = requests.get(url)

    # Data
    IDEntryTxt = IDEntry.get()

    data = response.json()
    game_data = data[str(APP_ID)]['data']
    game_name = game_data['name']

    price_data = None

    if response.status_code == 200:
        print(response.status_code)
        if 'type' in game_data:
            print(price_data)
            if 'price_overview' in game_data:
                price_data = game_data['price_overview']
                final_form_price = price_data['final_formatted']
                preform_price = price_data['initial']
                discount_amnt = price_data['discount_percent']
                developers = game_data['developers']

                IDLabel.config(text = str(IDEntryTxt))
                print("Paid game ID Deteced")
                PriceLabel.config(text = "The price is " + str(final_form_price))
                print(developers)
                DeveloperLabel.config(text = "It was developed by " + str(developers))

                if discount_amnt > 0:
                    PriceDiscount.config(text = "The original price is " + str(preform_price/100) + " on sale by " + str(discount_amnt) + "%")
                else:
                    PriceDiscount.config(text = "No discount!")

            else:
                IDLabel.config(text = str(IDEntryTxt))
                print("Free game ID Deteced")
                PriceLabel.config(text = "This game is free!")
            
            NameLabel.config(text = "The game is named " + str(game_name))
        else:
            IDLabel.config(text = "This is not Steam or doesn't exist!")
            print("Error: Unreognized or non-steam!")
    else:
        IDLabel.config(text = "Could not find Steam! Check your internet connection!")
        print("Error: Could not find Steam")



# GUI
TitleLabel = tk.Label(window, text = "Price Checker")
TitleLabel.pack()

IDLabel = tk.Label(window, text = "ID will appear here")
IDLabel.pack()

IDEntry = tk.Entry(window, width = 30)
IDEntry.pack(pady = 10)

IDSubmit = tk.Button(window, width = 20, text = "Submit", command = CheckSteam)
IDSubmit.pack()

NameLabel = tk.Label(window, text = "Name goes here!")
NameLabel.pack()

PriceLabel = tk.Label(window, text = "Price goes here!")
PriceLabel.pack(pady = 10)

PriceDiscount = tk.Label(window, text = "Discount goes here!")
PriceDiscount.pack()

DeveloperLabel = tk.Label(window, text = "Developers go here!")
DeveloperLabel.pack(pady = 10)

# Nothing below this
window.mainloop()