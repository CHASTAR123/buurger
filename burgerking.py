from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox

screen = Tk()
screen.title('Burger King')
screen.geometry('600x800')
screen.config(background='cyan')
def placeorder():
    b = burger_var.get()
    # t = topping_var.get()
    s = size_var.get()
    selected_topping = []
    if cheese_var.get():selected_topping.append('CHEESE')
    if lettuce_var.get():selected_topping.append('LETTUCE')
    if tomato_var.get():selected_topping.append('TOMATO')
    if onion_var.get():selected_topping.append('ONION')
    if pickles_var.get():selected_topping.append('PICKLES')
    if olives.get():selected_topping.append('OLIVES')
    toppings = ', '.join(selected_topping) if selected_topping else 'No extra toppings'



Label(
    screen,text='Welcome to Burger King',font=('arial', 15, 'bold'),background='cyan',border=20,relief='sunken').grid(pady=20, row=0, column=1)

Label(screen, text='Select your Burger').grid(row=2, column=0, padx= 25, pady = 20)
Label(screen, text='Select the Toppings').grid(row=2, column=1, padx= 25, pady = 20)
Label(screen, text='Select the Burger Size').grid(row=2, column=2, padx= 25, pady = 20)

burger_var = StringVar()
burger_options = Combobox(screen,textvariable=burger_var,values=["Whopper","Cheese burger","Chicken burger","Veg burger","Zinger burger"],  state = 'readonly')
burger_options.grid(row=3, column=1, padx= 25, pady = 20)
burger_options.set("Select Burger")

# topping_var = StringVar()
cheese_var = BooleanVar()
lettuce_var = BooleanVar()
tomato_var = BooleanVar()
onion_var = BooleanVar()
pickles_var = BooleanVar()
olives_var = BooleanVar()

Checkbutton(screen, text = 'cheese', variable= cheese_var).grid(row = 3 , column= 0)
Checkbutton(screen, text = 'lettuce', variable= lettuce_var).grid(row = 4 , column= 0)
Checkbutton(screen, text = 'tomato', variable= tomato_var).grid(row = 5 , column= 0)
Checkbutton(screen, text = 'onion', variable= onion_var).grid(row = 6 , column= 0)
Checkbutton(screen, text = 'pickles', variable= pickles_var).grid(row = 7 , column= 0)
Checkbutton(screen, text = 'olives', variable= olives_var).grid(row = 8 , column= 0)

# burger_topping = Combobox(screen,textvariable=topping_var,values=["Cheese","Lettuce","Tomato","Onion","Pickles", "Extra Cheexe"],  state = 'readonly')
# burger_topping.grid(row=3, column= 0, padx= 25, pady = 20)
# burger_topping.set("Select Topping")

size_var = StringVar()
burger_size = Combobox(screen,textvariable=size_var,values=["Small", "Medium", "Large"],  state = 'readonly')
burger_size.grid(row=3, column=2, padx= 25, pady = 20)
burger_size.set("Select Size")

Label(screen, text='Select Beverages').grid(row=4, column=0, columnspan=3, pady=20)

coke = BooleanVar()
sprite = BooleanVar()
fanta = BooleanVar()
water = BooleanVar()

Checkbutton(screen, text='Coke', variable=coke).grid(row=5, column=1, padx=20)
Checkbutton(screen, text='Sprite', variable=sprite).grid(row=6, column=1, padx=20)
Checkbutton(screen, text='Fanta', variable=fanta).grid(row=7, column= 1, padx=20)
Checkbutton(screen, text='Water', variable=water).grid(row=8, column=1)

Button(screen, text = 'Click to place order', bg = 'red', command = placeorder).grid(row = 10, column = 1)

screen.mainloop()
