import tkinter as tk
from tkinter import ttk, messagebox
class restaurantordermanagement:
    def __init__(self,scr):
        self.scr=scr
        self.scr.title("Restaurant Management Application")
        self.menuitems={"FRIES MEAL":2, "LUNCH MEAL":2, "BURGER MEAL":3, "PIZZA MEAL":4,"CHEESEBURGER": 2.5, "DRINKS":1}
        self.exchangerate=90
        self.setupbackground(scr)
        frame=ttk.Frame(scr)
        frame.place(relx=0.5,rely=0.5,anchor=tk.CENTER)
        ttk.Label(frame,text="Restaurant Order Management",font=("Arial", 20, "bold")).grid(row=0,columnspan=3,padx=10,pady=10)
        self.menulabels={}
        self.menuquantities={}
        for i, (item, price) in enumerate(self.menuitems.items(),start=1):
            label=ttk.Label(frame,text=f"{item} (${price}):", font=("Arial, 12"))
            label.grid(row=i,column=0,padx=10,pady=5)
            quantityentry=ttk.Entry(frame,width=5)
            quantityentry.grid(row=i,column=1,padx=10,pady=5)
            self.menuquantities[item]=quantityentry
        self.currencyvar=tk.StringVar()
        ttk.Label(frame,text="Currency:", font=("Arial", 12)).grid(row=len(self.menuitems)+1,column=0,padx=10,pady=5)
        currencydropdown=ttk.Combobox(frame,textvariable=self.currencyvar,state="readonly",width=18,values=("USD", "INR"))
        currencydropdown.grid(row=len(self.menuitems)+1,column=1,padx=10,pady=5)
        currencydropdown.current(0)
        self.currencyvar.trace("w",self.updatemenuprices)
        orderbutton=ttk.Button(frame,text="Place Order",command=self.placeorder)
        orderbutton.grid(row=len(self.menuitems)+2,columnspan=3,padx=10,pady=10)
    def setupbackground(self,scr):
        bgwidth, bgheight=800,600
        canvas=tk.Canvas(scr,width=bgwidth,height=bgheight)
        canvas.pack()
    def updatemenuprices(self,*args):
        currency=self.currencyvar.get()
        symbol="r-" if currency=="INR" else "$"
        rate=self.exchangerate if currency=="INR" else 1
        for item, label in self.menulabels.items():
            price= self.menuitems[item]*rate
            label.config(text=f"{item} ({symbol}{price}):")
    def placeorder(self):
        totalcost=0
        ordersummary="Order Summary:\n"
        currency=self.currencyvar.get()
        symbol="r-" if currency=="INR" else "$"
        rate=self.exchangerate if currency=="INR" else 1
        for item,entry in self.menuquantities.items():
            quantity=entry.get()
            if quantity.isdigit():
                quantity=int(quantity)
                price=self.menuitems[item]*rate
                cost=quantity*price
                totalcost+=cost
                if quantity>0:
                    orderquantity=0
                    orderquantity+=(f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n")
        if totalcost>0:
            ordersummary+=f"\nTotal Cost: {symbol}{totalcost}"
            messagebox.showinfo("Order Placed",ordersummary)
        else:
            messagebox.showerror("Error","Please Order at least one item")
if __name__=="__main__":
    scr=tk.Tk()
    app=restaurantordermanagement(scr)
    scr.geometry("800x600")
    scr.mainloop()