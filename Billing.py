from tkinter import *
import random
from tkinter import messagebox

class Bill_App:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.configure(bg="#0A7CFF")
        self.root.title("Restaurant Billing System")

        title = Label(self.root, text="Restaurant Billing System", bd=12, relief=RIDGE, font=("Arial Black", 20),
                      bg="#A569BD", fg="white").pack(fill=X)

        # ================================ VARIABLES ===============================================
        # Starter
        self.samosa = IntVar()
        self.paneer_tikka = IntVar()
        self.chicken_tikka = IntVar()
        self.veg_pakora = IntVar()
        self.papdi_chaat = IntVar()
        self.tomato_soup = IntVar()
        self.masala_papad = IntVar()

        # Main Course
        self.butter_chicken = IntVar()
        self.pasta = IntVar()
        self.rice = IntVar()
        self.paneer_masala = IntVar()
        self.palak_paneer = IntVar()
        self.daal = IntVar()
        self.chole_bhature = IntVar()

        # Snacks
        self.noodles = IntVar()
        self.aloo_tikki_chaat = IntVar()
        self.dahi_vada = IntVar()
        self.pav_bhaji = IntVar()
        self.bhel_puri = IntVar()
        self.soup_snack = IntVar()
        self.pakora = IntVar()

        # Totals and taxes
        self.total_starter = StringVar()
        self.total_main = StringVar()
        self.total_snack = StringVar()
        self.tax_starter = StringVar()
        self.tax_main = StringVar()
        self.tax_snack = StringVar()

        # Customer
        self.customer_name = StringVar()
        self.phone = StringVar()
        self.bill_no = StringVar()
        x = random.randint(1000, 9999)
        self.bill_no.set(str(x))

        # ================= CUSTOMER DETAILS ======================================
        details = LabelFrame(self.root, text="Customer Details", font=("Arial Black", 12), bg="#A569BD", fg="white",
                             relief=GROOVE, bd=10)
        details.place(x=0, y=80, relwidth=1)

        Label(details, text="Customer Name", font=("Arial Black", 14), bg="#A569BD", fg="white").grid(row=0, column=0,
                                                                                                      padx=15)
        Entry(details, width=30, borderwidth=4, textvariable=self.customer_name).grid(row=0, column=1, padx=8)

        Label(details, text="Contact No.", font=("Arial Black", 14), bg="#A569BD", fg="white").grid(row=0, column=2,
                                                                                                    padx=10)
        Entry(details, width=30, borderwidth=4, textvariable=self.phone).grid(row=0, column=3, padx=8)

        Label(details, text="Bill No.", font=("Arial Black", 14), bg="#A569BD", fg="white").grid(row=0, column=4,
                                                                                                padx=10)
        Entry(details, width=30, borderwidth=4, textvariable=self.bill_no).grid(row=0, column=5, padx=8)

        # ================= STARTER ===========================================
        starter_frame = LabelFrame(self.root, text="Starter", font=("Arial Black", 12), bg="#E5B4F3", fg="#6C3483",
                                   relief=GROOVE, bd=10)
        starter_frame.place(x=5, y=180, height=380, width=325)

        starters = [("Samosa", self.samosa), ("Paneer Tikka", self.paneer_tikka), ("Chicken Tikka", self.chicken_tikka),
                    ("Vegetable Pakora", self.veg_pakora), ("Papdi Chaat", self.papdi_chaat),
                    ("Tomato Soup", self.tomato_soup), ("Masala Papad", self.masala_papad)]

        for i, (name, var) in enumerate(starters):
            Label(starter_frame, text=name, font=("Arial Black", 11), bg="#E5B4F3", fg="#6C3483").grid(row=i, column=0,
                                                                                                    pady=11)
            Entry(starter_frame, width=15, borderwidth=2, textvariable=var).grid(row=i, column=1, padx=10)

        # ================= MAIN COURSE =========================================
        main_frame = LabelFrame(self.root, text="Main Course", font=("Arial Black", 12), bg="#E5B4F3", fg="#6C3483",
                                relief=GROOVE, bd=10)
        main_frame.place(x=340, y=180, height=380, width=325)

        mains = [("Butter Chicken", self.butter_chicken), ("Pasta", self.pasta), ("Basmati Rice", self.rice),
                 ("Paneer Masala", self.paneer_masala), ("Palak Paneer", self.palak_paneer),
                 ("Daal", self.daal), ("Chole Bhature", self.chole_bhature)]

        for i, (name, var) in enumerate(mains):
            Label(main_frame, text=name, font=("Arial Black", 11), bg="#E5B4F3", fg="#6C3483").grid(row=i, column=0,
                                                                                                   pady=11)
            Entry(main_frame, width=15, borderwidth=2, textvariable=var).grid(row=i, column=1, padx=10)

        # ================= SNACKS ================================================
        snack_frame = LabelFrame(self.root, text="Snacks", font=("Arial Black", 12), bg="#E5B4F3", fg="#6C3483",
                                 relief=GROOVE, bd=10)
        snack_frame.place(x=677, y=180, height=380, width=325)

        snacks = [("Noodles", self.noodles), ("Aloo Tikki Chaat", self.aloo_tikki_chaat), ("Dahi Vada", self.dahi_vada),
                  ("Pav Bhaji", self.pav_bhaji), ("Bhel Puri", self.bhel_puri), ("Soup", self.soup_snack),
                  ("Pakora", self.pakora)]

        for i, (name, var) in enumerate(snacks):
            Label(snack_frame, text=name, font=("Arial Black", 11), bg="#E5B4F3", fg="#6C3483").grid(row=i, column=0,
                                                                                                   pady=11)
            Entry(snack_frame, width=15, borderwidth=2, textvariable=var).grid(row=i, column=1, padx=10)

        # ================= BILL AREA =============================================
        billarea_frame = Frame(self.root, bd=10, relief=GROOVE, bg="#E5B4F3")
        billarea_frame.place(x=1010, y=188, width=330, height=372)

        Label(billarea_frame, text="Bill Area", font=("Arial Black", 17), bd=7, relief=GROOVE, bg="#E5B4F3",
              fg="#6C3483").pack(fill=X)

        scrol_y = Scrollbar(billarea_frame, orient=VERTICAL)
        self.txtarea = Text(billarea_frame, yscrollcommand=scrol_y.set)
        scrol_y.pack(side=RIGHT, fill=Y)
        scrol_y.config(command=self.txtarea.yview)
        self.txtarea.pack(fill=BOTH, expand=1)

        # ================= BILL SUMMARY =========================================
        summary_frame = LabelFrame(self.root, text="Billing Summary", font=("Arial Black", 12), bg="#A569BD", fg="white",
                                   relief=GROOVE, bd=10)
        summary_frame.place(x=0, y=560, relwidth=1, height=137)

        Label(summary_frame, text="Total Starter Price", font=("Arial Black", 11), bg="#A569BD", fg="white").grid(row=0,
                                                                                                                 column=0)
        Entry(summary_frame, width=30, borderwidth=2, textvariable=self.total_starter).grid(row=0, column=1, padx=10,
                                                                                           pady=7)

        Label(summary_frame, text="Total Main Course Price", font=("Arial Black", 11), bg="#A569BD", fg="white").grid(
            row=1, column=0)
        Entry(summary_frame, width=30, borderwidth=2, textvariable=self.total_main).grid(row=1, column=1, padx=10,
                                                                                         pady=7)

        Label(summary_frame, text="Total Snacks Price", font=("Arial Black", 11), bg="#A569BD", fg="white").grid(row=2,
                                                                                                                column=0)
        Entry(summary_frame, width=30, borderwidth=2, textvariable=self.total_snack).grid(row=2, column=1, padx=10,
                                                                                         pady=7)

        Label(summary_frame, text="Starter Tax", font=("Arial Black", 11), bg="#A569BD", fg="white").grid(row=0, column=2)
        Entry(summary_frame, width=30, borderwidth=2, textvariable=self.tax_starter).grid(row=0, column=3, padx=10,
                                                                                          pady=7)

        Label(summary_frame, text="Main Course Tax", font=("Arial Black", 11), bg="#A569BD", fg="white").grid(row=1,
                                                                                                             column=2)
        Entry(summary_frame, width=30, borderwidth=2, textvariable=self.tax_main).grid(row=1, column=3, padx=10,
                                                                                        pady=7)

        Label(summary_frame, text="Snacks Tax", font=("Arial Black", 11), bg="#A569BD", fg="white").grid(row=2, column=2)
        Entry(summary_frame, width=30, borderwidth=2, textvariable=self.tax_snack).grid(row=2, column=3, padx=10,
                                                                                        pady=7)

        # ================= BUTTONS ================================================
        button_frame = Frame(summary_frame, bd=7, relief=GROOVE, bg="#6C3483")
        button_frame.place(x=830, width=500, height=95)

        Button(button_frame, text="Total Bill", font=("Arial Black", 15), pady=10, bg="#E5B4F3", fg="#6C3483",
               command=self.total).grid(row=0, column=0, padx=12)
        Button(button_frame, text="Clear Field", font=("Arial Black", 15), pady=10, bg="#E5B4F3", fg="#6C3483",
               command=self.clear).grid(row=0, column=1, padx=10, pady=6)
        Button(button_frame, text="Exit", font=("Arial Black", 15), pady=10, bg="#E5B4F3", fg="#6C3483", width=8,
               command=self.exit1).grid(row=0, column=2, padx=10, pady=6)

        self.intro()

    # ================== BILLING METHODS ===========================================
    def intro(self):
        self.txtarea.delete(1.0, END)
        self.txtarea.insert(END, "\tWELCOME TO SUPER MARKET\n\tPhone-No.739275410")
        self.txtarea.insert(END, f"\n\nBill no. : {self.bill_no.get()}")
        self.txtarea.insert(END, f"\nCustomer Name : {self.customer_name.get()}")
        self.txtarea.insert(END, f"\nPhone No. : {self.phone.get()}")
        self.txtarea.insert(END, "\n====================================\n")
        self.txtarea.insert(END, "\nProduct\t\tQty\tPrice\n")
        self.txtarea.insert(END, "\n====================================\n")

    def total(self):
        if self.customer_name.get() == "" or self.phone.get() == "":
            messagebox.showerror("Error", "Fill the complete Customer Details!!")
            return

        # Starter prices
        starter_prices = [120, 40, 10, 20, 30, 60, 15]
        starter_vars = [self.samosa, self.paneer_tikka, self.chicken_tikka, self.veg_pakora,
                        self.papdi_chaat, self.tomato_soup, self.masala_papad]
        self.starter_total = sum([var.get() * price for var, price in zip(starter_vars, starter_prices)])
        self.total_starter.set(f"{self.starter_total} Rs")
        self.tax_starter.set(f"{round(self.starter_total * 0.05, 2)} Rs")

        # Main course prices
        main_prices = [42, 120, 160, 113, 55, 76, 480]
        main_vars = [self.butter_chicken, self.pasta, self.rice, self.paneer_masala,
                     self.palak_paneer, self.daal, self.chole_bhature]
        self.main_total = sum([var.get() * price for var, price in zip(main_vars, main_prices)])
        self.total_main.set(f"{self.main_total} Rs")
        self.tax_main.set(f"{round(self.main_total * 0.01, 2)} Rs")

        # Snacks prices
        snack_prices = [30, 180, 500, 130, 85, 100, 20]
        snack_vars = [self.noodles, self.aloo_tikki_chaat, self.dahi_vada, self.pav_bhaji,
                      self.bhel_puri, self.soup_snack, self.pakora]
        self.snack_total = sum([var.get() * price for var, price in zip(snack_vars, snack_prices)])
        self.total_snack.set(f"{self.snack_total} Rs")
        self.tax_snack.set(f"{round(self.snack_total * 0.10, 2)} Rs")

        # Total bill
        self.total_bill = self.starter_total + self.main_total + self.snack_total + \
                          round(self.starter_total * 0.05, 2) + round(self.main_total * 0.01, 2) + \
                          round(self.snack_total * 0.10, 2)
        self.total_all_bill = f"{self.total_bill} Rs"

        self.billarea()

    def billarea(self):
        self.intro()
        items = [
            ("Samosa", self.samosa, 120),
            ("Paneer Tikka", self.paneer_tikka, 120),
            ("Chicken Tikka", self.chicken_tikka, 150),
            ("Vegetable Pakora", self.veg_pakora, 80),
            ("Papdi Chaat", self.papdi_chaat, 50),
            ("Tomato Soup", self.tomato_soup, 60),
            ("Masala Papad", self.masala_papad, 40),
            ("Butter Chicken", self.butter_chicken, 200),
            ("Pasta", self.pasta, 120),
            ("Basmati Rice", self.rice, 160),
            ("Paneer Masala", self.paneer_masala, 110),
            ("Palak Paneer", self.palak_paneer, 150),
            ("Daal", self.daal, 76),
            ("Chole Bhature", self.chole_bhature, 180),
            ("Noodles", self.noodles, 160),
            ("Aloo Tikki Chaat", self.aloo_tikki_chaat, 180),
            ("Dahi Vada", self.dahi_vada, 60),
            ("Pav Bhaji", self.pav_bhaji, 130),
            ("Bhel Puri", self.bhel_puri, 85),
            ("Soup", self.soup_snack, 100),
            ("Pakora", self.pakora, 45)
        ]
        for name, var, price in items:
            if var.get() != 0:
                self.txtarea.insert(END, f"{name}\t\t{var.get()}\t{var.get() * price}\n")

        self.txtarea.insert(END, "------------------------------------\n")
        self.txtarea.insert(END, f"Starter Tax : {self.tax_starter.get()}\n")
        self.txtarea.insert(END, f"Main Course Tax : {self.tax_main.get()}\n")
        self.txtarea.insert(END, f"Snacks Tax : {self.tax_snack.get()}\n")
        self.txtarea.insert(END, f"Total Bill Amount : {self.total_all_bill}\n")
        self.txtarea.insert(END, "------------------------------------\n")

    def clear(self):
        for var in [self.samosa, self.paneer_tikka, self.chicken_tikka, self.veg_pakora, self.papdi_chaat,
                    self.tomato_soup, self.masala_papad,
                    self.butter_chicken, self.pasta, self.rice, self.paneer_masala, self.palak_paneer, self.daal,
                    self.chole_bhature,
                    self.noodles, self.aloo_tikki_chaat, self.dahi_vada, self.pav_bhaji, self.bhel_puri, self.soup_snack,
                    self.pakora]:
            var.set(0)
        for s in [self.total_starter, self.total_main, self.total_snack, self.tax_starter, self.tax_main,
                  self.tax_snack, self.customer_name, self.phone]:
            s.set("")
        x = random.randint(1000, 9999)
        self.bill_no.set(str(x))
        self.txtarea.delete(1.0, END)

    def exit1(self):
        self.root.destroy()


root = Tk()
obj = Bill_App(root)
root.mainloop()
