from tkinter import *
import math, random, os;
import mysql.connector
from tkinter import messagebox

class BillApp:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Bill")
        title=Label(self.root, text="Billing Software", bd=20,relief=RIDGE, bg="aqua", fg="teal", font=("Calibri", 40, "Bold"),pady=2).pack(fill=X)

        self.hpLaptop = IntVar()
        self.dellLaptop = IntVar()
        self.asusLaptop = IntVar()
        self.lenovoLaptop = IntVar()
        self.appleLaptop = IntVar()

        self.iphone= IntVar()
        self.samsung = IntVar()
        self.oneplus = IntVar()
        self.realme = IntVar()
        self.redmi = IntVar()

        self.intelTV = IntVar()
        self.sonyTV = IntVar()
        self.panasonicTV = IntVar()
        self.cromaTV = IntVar()
        self.xiaomiTV = IntVar()

        self.laptopPrice = StringVar()
        self.mobilePrice = StringVar()
        self.TVPrice = StringVar()

        self.laptopTax = StringVar()
        self.mobileTax = StringVar()
        self.TVTax = StringVar()

        self.CustomerName=StringVar()
        self.CustomerNo=StringVar()

        self.billNo=StringVar()
        x=random.radiant(0000,9999)
        self.billNo.set(x)

        self.search= StringVar()

        F1=LabelFrame(self.root, bd=10, relief=GROOVE, text="Customer Details", font=("Calibri", 12, "bold"), fg="yellow", bg="black")
        F1.place(x=0, y=80, relwidth=1)

        customerName_label=Label(F1, text="Customer Name", bg="Aqua", fg="teal", font=("Calibri", 12, "bold")).grid( row=0, column=0, padx=20, pady=5)
        customerName_txt=Entry(F1, width=15, font="Arial 12", textvariable=self.CustomerName,bd=7, relief=SUNKEN).grid(row=0,column=1, padx=10, pady=5)

        customerPHN_label = Label(F1, text="Contact No.", bg="Aqua", fg="teal", font=("Calibri", 12, "bold")).grid(row=0, column=2, padx=20, pady=5)
        customerPHN_txt = Entry(F1, font="Arial 12", width=15, textvariable=self.CustomerNo, bd=7, relief=SUNKEN).grid(row=0,column=3, padx=10, pady=5)

        bill_label = Label(F1, text="Bill No.", bg="Aqua", fg="teal", font=("Calibri", 12, "bold")).grid(row=0, column=4, padx=20, pady=5)
        bill_txt = Entry(F1, width=15, font="Arial 12", textvariable=self.search, bd=7,relief=SUNKEN).grid(row=0, column=5, padx=10, pady=5)

        bill_button=Button(F1, text="Search", command=self.find_bill,width=15, font="Arial 12",bd=7,relief=SUNKEN).grid(row=0, column=6, padx=10, pady=5)

        F2= LabelFrame(self.root, bd=10, relief=GROOVE, text="Laptop Price", font=("Calibri", 12, "bold"), fg="yellow", bg="aqua")
        F2.place(x=10, y=180, width=330, height=380)

        hp_lbl=Label(F2, text="HP Laptop", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid( row=0, column=0, padx=10, pady=10, sticky="w")
        hp_txt=Entry(F2, width=10, textvariable=self.hpLaptop, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid( row=0, column=1, padx=10, pady=10)

        dell_lbl = Label(F2, text="Dell Laptop", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=1, column=0,padx=10, pady=10, sticky="w")
        dell_txt = Entry(F2, width=10, textvariable=self.dellLaptop, font=("Calibri", 12, "bold"), bd=5,relief=SUNKEN).grid(row=1, column=1, padx=10, pady=10)

        asus_lbl = Label(F2, text="Lenovo Laptop", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=2,column=0,padx=10, pady=10, sticky="w")
        asus_txt = Entry(F2, width=10, textvariable=self.asusLaptop, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=2, column=1, padx=10, pady=10)

        lenovo_lbl = Label(F2, text="Asus Laptop", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=3, column=0,padx=10, pady=10, sticky="w")
        lenovo_txt = Entry(F2, width=10, textvariable=self.lenovoLaptop, font=("Calibri", 12, "bold"), bd=5,relief=SUNKEN).grid(row=3, column=1, padx=10, pady=10)

        apple_lbl = Label(F2, text="Apple Laptop", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=4, column=0,padx=10, pady=10, sticky="w")
        apple_txt = Entry(F2, width=10, textvariable=self.appleLaptop, font=("Calibri", 12, "bold"), bd=5,  relief=SUNKEN).grid(row=4, column=1, padx=10, pady=10)

        F3=LabelFrame(self.root, bd=10, relief=GROOVE, text="Mobile Price", font=("Calibri", 12, "bold"), fg="yellow", bg="aqua")
        F3.place(x=344, y=180, width=330, height=380)

        iphone_lbl = Label(F3, text="iPhone", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=0, column=0,padx=10, pady=10, sticky="w")
        iphone_txt = Entry(F3, width=10, textvariable=self.iphone, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=0, column=1, padx=10, pady=10)

        samsung_lbl = Label(F3, text="Samsung", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=1,column=0,padx=10, pady=10, sticky="w")
        samsung_txt = Entry(F3, width=10, textvariable=self.samsung, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=1, column=1, padx=10, pady=10)

        oneplus_lbl = Label(F3, text="Oneplus", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=2,column=0,padx=10, pady=10, sticky="w")
        oneplus_txt = Entry(F3, width=10, textvariable=self.oneplus, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=2, column=1, padx=10, pady=10)

        realme_lbl = Label(F3, text="Realme", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=3,column=0,padx=10, pady=10, sticky="w")
        realme_txt = Entry(F3, width=10, textvariable=self.realme, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=3, column=1, padx=10, pady=10)

        redmi_lbl = Label(F3, text="Redmi", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=4,column=0,padx=10, pady=10, sticky="w")
        redmi_txt = Entry(F3, width=10, textvariable=self.redmi, font=("Calibri", 12, "bold"), bd=5,relief=SUNKEN).grid(row=4, column=1, padx=10, pady=10)

        F4 = LabelFrame(self.root, bd=10, relief=GROOVE, text="TV Price", font=("Calibri", 12, "bold"), fg="yellow",bg="aqua")
        F4.place(x=678, y=180, width=330, height=380)

        intel_lbl = Label(F3, text="Intel TV", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=0,column=0,padx=10, pady=10, sticky="w")
        intel_txt = Entry(F3, width=10, textvariable=self.intelTV, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=0, column=1, padx=10, pady=10)

        sony_lbl = Label(F3, text="Sony TV", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=1,column=0,padx=10, pady=10, sticky="w")
        sony_txt = Entry(F3, width=10, textvariable=self.sonyTV, font=("Calibri", 12, "bold"), bd=5,relief=SUNKEN).grid(row=1, column=1, padx=10, pady=10)

        panasonic_lbl = Label(F3, text="Panasonic TV", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=2,column=0,padx=10, pady=10, sticky="w")
        panasonic_txt = Entry(F3, width=10, textvariable=self.panasonicTV, font=("Calibri", 12, "bold"), bd=5,  relief=SUNKEN).grid(row=2, column=1, padx=10, pady=10)

        chroma_lbl = Label(F3, text="Chroma TV", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=3,column=0,padx=10, pady=10, sticky="w")
        chroma_txt = Entry(F3, width=10, textvariable=self.chromaTV, font=("Calibri", 12, "bold"), bd=5,  relief=SUNKEN).grid(row=3, column=1, padx=10, pady=10)

        xiaomi_lbl = Label(F3, text="Xiaomi TV", font=("Calibri", 12, "bold"), bg="aqua", fg="teal").grid(row=4,column=0,padx=10, pady=10, sticky="w")
        xiaomi_txt = Entry(F3, width=10, textvariable=self.xiaomiTV, font=("Calibri", 12, "bold"), bd=5, relief=SUNKEN).grid(row=4, column=1, padx=10, pady=10)

        F5 = LabelFrame(self.root, bd=10, relief=GROOVE)
        F5.place(x=1010, y=180, width=400, height=380)
        bill_title = Label(F5, text=" Bill Area", font="arial 15 bold", bd=7, relief=GROOVE).pack(fill=X)
        scrol_y = Scrollbar(F5, orient=VERTICAL)
        self.txtarea = Text(F5, yscrollcommand=scrol_y.set)
        scrol_y.pack(side=RIGHT, fill=Y)
        scrol_y.config(command=self.txtarea.yview)
        self.txtarea.pack(fill=BOTH, expand=1)

        F6 = LabelFrame(self.root, bd=10, relief=GROOVE, text="", font=("Calibri", 15, "bold"), fg="yellow",bg="aqua")
        F6.place(x=0, y=565, relwidth=1, height=190)

        m1_1b1 = Label(F6, text="Total Laptops Price", bg="aqua", fg="teal",font=("Calibri", 14, "bold")).grid(row=0, column=0, padx=20, pady=1, sticky="w")
        m1_txt = Entry(F6, width=18, textvariable=self.laptopPrice, font="arial 10 bold", bd=7, relief=SUNKEN).grid(row=0, column=1, padx=20, pady=12)

        m2_1b1 = Label(F6, text="Total Mobiles Price", bg="aqua", fg="teal",font=("Calibri", 14, "bold")).grid(row=1, column=0, padx=20, pady=1, sticky="w")
        m2_txt = Entry(F6, width=18, font="arial 10 bold", textvariable=self.mobilePrice, bd=7, relief=SUNKEN).grid(row=1, column=1, padx=15, pady=11)

        m3_1b1 = Label(F6, text="Total TVs Price", bg="aqua", fg="teal", font=("Calibri", 14, "bold")).grid(row=2, column=0, padx=20, pady=1, sticky="w")
        m3_txt = Entry(F6, width=18, font="arial 10 bold", textvariable=self.TVPrice, bd=7, relief=SUNKEN).grid(row=2, column=1, padx=10, pady=10)

        c1_1b1 = Label(F6, text=" Laptops Tax", bg="aqua", fg="teal", font=("Calibri", 14, "bold")).grid(row=0, column=2, padx=20, pady=1, sticky="w")
        c1_txt = Entry(F6, width=18, font="arial 10 bold", textvariable=self.laptopTax, bd=7, relief=SUNKEN).grid( row=0, column=3, padx=20, pady=15)

        c2_1b1 = Label(F6, text=" Mobiles Tax", bg="aqua", fg="teal", font=("Calibri", 14, "bold")).grid(row=1, column=2, padx=20, pady=1, sticky="w")
        c2_txt = Entry(F6, width=18, font="arial 10 bold", textvariable=self.mobileTax, bd=7, relief=SUNKEN).grid(row=1, column=3, padx=20, pady=11)

        c3_1b1 = Label(F6, text=" TVs Tax", bg="aqua", fg="teal", font=("Calibri", 14, "bold")).grid(row=2,column=2, padx=20, pady=1, sticky="w")
        c3_txt = Entry(F6, width=18, textvariable=self.TVTax, font="arial 10 bold", bd=7, relief=SUNKEN).grid(row=2,column=3, padx=20, pady=11)


        btn_F = Frame(F6, bd=7, relief=GROOVE)
        btn_F.place(x=760, width=650, height=160)

        total_btn = Button(btn_F, command=self.total, text="Total", bg="cadetblue", fg="white", bd=2, pady=20, width=10,font="arial 15 bold").grid(row=0, column=0, padx=15, pady=2)

        GBill_btn = Button(btn_F, text="Genrate Bill", command=self.bill_area, bg="cadetblue", fg="white", bd=2,pady=20, width=10, font="arial 15 bold").grid(row=0, column=1, padx=10, pady=8)

        Clear_btn = Button(btn_F, text="Clear", command=self.clear_data, bg="cadetblue", fg="white", bd=2, pady=20,width=10, font="arial 15 bold").grid(row=0, column=2, padx=12, pady=14)

        Exit_btn = Button(btn_F, text="Exit", command=self.Exit_app, bg="cadetblue", fg="white", bd=2, pady=20, width=10, font="arial 15 bold").grid(row=0, column=3, padx=13, pady=15)

        self.welcome_bill()

        def total(self):
            self.l_hp_laptop_p = self.hpLaptop.get() * 40000
            self.l_dell_laptop_p = self.dellLaptop.get() * 35000
            self.l_asus_laptop_p = self.asusLaptop.get() * 75000
            self.l_lenovo_laptop_p = self.lenovoLaptop.get() * 43000
            self.l_apple_laptop_p = self.appleLaptop.get() * 90000

            self.total_laptops_price = float(
                self.l_hp_laptop_p +
                self.l_dell_laptop_p +
                self.l_lenovo_laptop_p +
                self.l_asus_laptop_p +
                self.l_apple_laptop_p
            )
            self.laptopPrice.set("Rs.    " + str(self.total_laptops_price))
            self.l_tax = round((self.total_laptops_price * 0.05), 2)
            self.laptopTax.set("Rs.   " + str(self.l_tax))

            self.p_iPhone_p = self.iphone.get() * 50000
            self.p_samsung_p = self.samsung.get() * 24000
            self.p_oneplus_p = self.oneplus.get() * 35000
            self.p_realme_p = self.realme.get() * 20000
            self.p_redmi_p = self.redmi.get() * 150000

            self.total_phones_price = float(
                self.p_iphone_p +
                self.p_samsung_p +
                self.p_oneplus_p +
                self.p_realme_p +
                self.redmi
            )
            self.phones_price.set("Rs.    " + str(self.total_phones_price))
            self.p_tax = round((self.total_phones_price * 0.1), 2)
            self.phones_tax.set("Rs.   " + str(self.p_tax))

            self.leds_sony_p = self.sony.get() * 30000
            self.leds_samsung_p = self.samsung.get() * 29000
            self.leds_croma_p = self.croma.get() * 15500
            self.leds_xiaomi_p = self.xiaomi.get() * 20000
            self.leds_toshiba_p = self.toshiba.get() * 13500
            self.leds_panasonic_p = self.panasonic.get() * 25000

            self.total_leds_price = float(
                self.leds_sony_p +
                self.leds_samsung_p +
                self.leds_croma_p +
                self.leds_xiaomi_p +
                self.leds_toshiba_p +
                self.leds_panasonic_p
            )
            self.leds_price.set("Rs.  " + str(self.total_leds_price))
            self.led_tax = round((self.total_leds_price * 0.05), 2)
            self.leds_tax.set("Rs.  " + str(self.led_tax))

            self.Total_bill = float(self.total_laptops_price +
                                    self.total_phones_price +
                                    self.total_leds_price +
                                    self.l_tax +
                                    self.p_tax +
                                    self.led_tax
                                    )

        def welcome_bill(self):

            self.txtarea.delete('1.0', END)
            self.txtarea.insert(END, "\t Welcome Webcode Reatil \n")
            self.txtarea.insert(END, f"\n Bill Number : {self.bill_no.get()}")
            self.txtarea.insert(END, f"\n Customer Name : {self.c_name.get()}")
            self.txtarea.insert(END, f"\n Phone Number : {self.c_phon.get()}")
            self.txtarea.insert(END, f"\n============================================")
            self.txtarea.insert(END, f"\n Products\t\t QTY\t\t Price")
            self.txtarea.insert(END, f"\n============================================")

        def bill_area(self):
            if self.c_name.get() == "" or self.c_phon.get() == "":
                messagebox.showerror("Error", "Customer details are must")
            elif self.laptops_price.get() == "Rs.  0.0" and self.phones_price.get() == "Rs.  0.0" and self.leds_price.get() == "Rs.  0.0":
                messagebox.showerror("Error", "No Product puchased")
            else:
                self.welcome_bill()
                myconn = mysql.connector.connect(host="localhost", user="root", passwd="Shumayla@123",
                                                 database="billingpy")
                cur = myconn.cursor()
                cur.execute("insert into customers values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (self.bill_no.get(),
                                                                                            self.c_name.get(),
                                                                                            self.c_phon.get(),
                                                                                            self.total_laptops_price,
                                                                                            self.total_phones_price,
                                                                                            self.total_leds_price,
                                                                                            self.laptops_tax.get(),
                                                                                            self.phones_tax.get(),
                                                                                            self.leds_tax.get(),
                                                                                            self.Total_bill))

                cur.execute("insert into  Laptop values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (self.bill_no.get(),
                                                                                                self.c_name.get(),
                                                                                                self.c_phon.get(),
                                                                                                self.l_hp_laptop_p,
                                                                                                self.l_dell_laptop_p,
                                                                                                self.l_lenovo_laptop_p,
                                                                                                self.l_asus_laptop_p,
                                                                                                self.l_apple_laptop_p,
                                                                                                self.l_acer_laptop_p,
                                                                                                self.total_laptops_price,
                                                                                                self.laptops_tax.get(),
                                                                                                self.Total_bill))
                myconn.commit()
                print(cur.rowcount, "record inserted!")
                myconn.close()
            # ====Laptops====
            if self.hp_laptop.get() != 0:
                self.txtarea.insert(END, f"\n hp laptop\t\t{self.hp_laptop.get()}\t\t{self.l_hp_laptop_p}")
            if self.dell_laptop.get() != 0:
                self.txtarea.insert(END, f"\n dell laptop\t\t{self.dell_laptop.get()}\t\t{self.l_dell_laptop_p}")
            if self.lenovo_laptop.get() != 0:
                self.txtarea.insert(END, f"\n lenovo laptop\t\t{self.lenovo_laptop.get()}\t\t{self.l_lenovo_laptop_p}")
            if self.asus_laptop.get() != 0:
                self.txtarea.insert(END, f"\n asus laptop\t\t{self.asus_laptop.get()}\t\t{self.l_asus_laptop_p}")
            if self.apple_laptop.get() != 0:
                self.txtarea.insert(END, f"\n apple laptop\t\t{self.apple_laptop.get()}\t\t{self.l_apple_laptop_p}")
            if self.acer_laptop.get() != 0:
                self.txtarea.insert(END, f"\n acer laptop\t\t{self.acer_laptop.get()}\t\t{self.l_acer_laptop_p}")

            # ====Phones====
            if self.apple_iPhone.get() != 0:
                self.txtarea.insert(END, f"\n apple iPhone\t\t{self.apple_iPhone.get()}\t\t{self.p_apple_iPhone_p}")
            if self.samsungP.get() != 0:
                self.txtarea.insert(END, f"\n samsungP\t\t{self.samsungP.get()}\t\t{self.p_samsungP_p}")
            if self.oneplusP.get() != 0:
                self.txtarea.insert(END, f"\n oneplusP\t\t{self.oneplusP.get()}\t\t{self.p_oneplusP_p}")
            if self.realmeP.get() != 0:
                self.txtarea.insert(END, f"\n realmeP\t\t{self.realmeP.get()}\t\t{self.p_realmeP_p}")
            if self.oppoP.get() != 0:
                self.txtarea.insert(END, f"\n oppoP\t\t{self.oppoP.get()}\t\t{self.p_oppoP_p}")
            if self.vivoP.get() != 0:
                self.txtarea.insert(END, f"\n vivoP\t\t{self.vivoP.get()}\t\t{self.p_vivoP_p}")

            # ====LEDS====
            if self.sony.get() != 0:
                self.txtarea.insert(END, f"\n sony\t\t{self.sony.get()}\t\t{self.leds_sony_p}")
            if self.samsung.get() != 0:
                self.txtarea.insert(END, f"\n samsung\t\t{self.samsung.get()}\t\t{self.leds_samsung_p}")
            if self.croma.get() != 0:
                self.txtarea.insert(END, f"\n croma\t\t{self.croma.get()}\t\t{self.leds_croma_p}")
            if self.xiaomi.get() != 0:
                self.txtarea.insert(END, f"\n xiaomi\t\t{self.xiaomi.get()}\t\t{self.leds_xiaomi_p}")
            if self.toshiba.get() != 0:
                self.txtarea.insert(END, f"\n toshiba\t\t{self.toshiba.get()}\t\t{self.leds_toshiba_p}")
            if self.panasonic.get() != 0:
                self.txtarea.insert(END, f"\n panasonic\t\t{self.panasonic.get()}\t\t{self.leds_panasonic_p}")

            self.txtarea.insert(END, f"\n--------------------------------------------")
            if self.laptops_tax.get() != " Rs. 0.0":
                self.txtarea.insert(END, f"\n Laptops Tax\t\t\t{self.laptops_tax.get()}")

            if self.phones_tax.get() != " Rs. 0.0":
                self.txtarea.insert(END, f"\n Phones Tax\t\t\t{self.phones_tax.get()}")

            if self.leds_tax.get() != " Rs. 0.0":
                self.txtarea.insert(END, f"\n LEDs Tax\t\t\t{self.leds_tax.get()}")

            self.txtarea.insert(END, f"\n Total Bill :  \t\t\t Rs. {str(self.Total_bill)}")
            self.txtarea.insert(END, f"\n--------------------------------------------")
            self.save_bill()

        def save_bill(self):
            op = messagebox.askyesno("save Bill", "Do you want to save the Bill?")
            if op > 0:

                self.bill_data = self.txtarea.get('1.0', END)
                f1 = open("bills/" + str(self.bill_no.get()) + " .txt", "w")
                f1.write(self.bill_data)
                f1.close()
                messagebox.showinfo("Saved", f"Bill no. : {self.bill_no.get()} saved Successfully")
            else:
                return

        def find_bill(self):
            present = "no"
            for i in os.listdir("bills/"):
                if i.split(' . ')[0] == self.search_bill.get():
                    f1 = open(f"bills/{i}", "r")
                    self.txtarea.delete('1.0', END)
                    for d in f1:
                        self.txtarea.insert(END, d)
                    f1.close()
                    present = "yes"
            if present == "no":
                messagebox.showerror("Error", "Invalid Bill No.")

        def clear_data(self):
            op = messagebox.askyesno("Clear", "Do you really want to Clear?")
            if op > 0:
                # ==========Laptops============
                self.hp_laptop.set(0)
                self.dell_laptop.set(0)
                self.lenovo_laptop.set(0)
                self.asus_laptop.set(0)
                self.apple_laptop.set(0)
                self.acer_laptop.set(0)
                # ==========Phones============
                self.apple_iPhone.set(0)
                self.samsungP.set(0)
                self.oneplusP.set(0)
                self.realmeP.set(0)
                self.oppoP.set(0)
                self.vivoP.set(0)
                # ===========LEDs=============
                self.sony.set(0)
                self.samsung.set(0)
                self.croma.set(0)
                self.xiaomi.set(0)
                self.toshiba.set(0)
                self.panasonic.set(0)

                # ===========Total Product Price & Tax Variable==========
                self.laptops_price.set(" ")
                self.phones_price.set(" ")
                self.leds_price.set(" ")

                self.laptops_tax.set(" ")
                self.phones_tax.set(" ")
                self.leds_tax.set(" ")

                # ==========Customer===========
                self.c_name.set(" ")
                self.c_phon.set(" ")

                self.bill_no.set(" ")
                x = random.randint(1000, 9999)
                self.bill_no.set(str(x))

                self.search_bill.set(" ")
                self.welcome_bill()

        def Exit_app(self):
            op = messagebox.askyesno("Exit", "Do you really want to exit?")
            if op > 0:
                self.root.destroy()

    if __name__ == "__main__":
        root = Tk()
        obj = Bill_App(root)
        root.mainloop()














