import tkinter as tk
from tkinter import ttk, messagebox

class CafeLofiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cafe Lofi - Relaxing Coffee Experience")
        self.root.geometry("900x750")
        self.root.configure(bg='#f0f0f0')
        
        self.cart = []
        self.total = 0
        
        self.create_widgets()
    
    def format_rupiah(self, amount):
        """Format angka menjadi format Rupiah yang benar"""
        return f"Rp {amount:,.0f}".replace(",", ".")
    
    def create_widgets(self):
        # Configure style
        style = ttk.Style()
        style.configure('Custom.TButton', 
                       background='#8B4513', 
                       foreground='white',
                       font=('Helvetica', 10, 'bold'),
                       padding=10)
        
        style.map('Custom.TButton',
                 background=[('active', '#6B3410'), ('pressed', '#5A2A0A')])
        
        # Header
        header_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=10)
        header_frame.pack(fill='x')
        
        title = tk.Label(header_frame, text="CAFE LOFI", 
                        font=('Helvetica', 20, 'bold'), 
                        fg='#2d1a0c', bg='#f0f0f0')
        title.pack()
        
        subtitle = tk.Label(header_frame, text="Relaxing Coffee Experience", 
                           font=('Helvetica', 12), 
                           fg='#5a3825', bg='#f0f0f0')
        subtitle.pack()
        
        # Separator
        separator1 = tk.Frame(self.root, height=2, bg='#cccccc')
        separator1.pack(fill='x', padx=20, pady=10)
        
        # Welcome message
        welcome_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=5)
        welcome_frame.pack(fill='x')
        
        welcome = tk.Label(welcome_frame, 
                         text="Selamat datang di Cafe Lofi! Nikmati momen santai dengan kopi terbaik.", 
                         font=('Helvetica', 10), 
                         fg='#5a3825', bg='#f0f0f0')
        welcome.pack()
        
        # Separator
        separator2 = tk.Frame(self.root, height=2, bg='#cccccc')
        separator2.pack(fill='x', padx=20, pady=10)
        
        # Menu frame
        menu_frame = tk.Frame(self.root, bg='#f0f0f0')
        menu_frame.pack(pady=10, padx=20, fill='both', expand=True)
        
        # Coffee menu
        coffee_label = tk.Label(menu_frame, text="MENU KOPI LOFI", 
                              font=('Helvetica', 16, 'bold'), 
                              fg='#2d1a0c', bg='#f0f0f0')
        coffee_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))
        
        # Menu items dengan format harga yang diperbaiki
        menus = [
            {"name": "Lofi Latte", "desc": "Kopi dengan susu steamed lembut", "price": 24000},
            {"name": "Chill Cappuccino", "desc": "Kopi dengan busa susu creamy", "price": 22000},
            {"name": "Relaxing Americano", "desc": "Kopi murni yang nikmat", "price": 18000},
            {"name": "Vibe Croissant", "desc": "Pastry renyah ala Prancis", "price": 15000},
            {"name": "Mellow Sandwich", "desc": "Roti isi sayuran dan daging premium", "price": 25000},
            {"name": "Chocolate Mood Muffin", "desc": "Muffin dengan chips coklat premium", "price": 12000},
        ]
        
        # Create menu items
        for i, menu in enumerate(menus):
            frame = tk.Frame(menu_frame, bg='white', relief='solid', bd=1, padx=15, pady=15)
            if i < 3:
                frame.grid(row=1, column=i, padx=10, pady=5, sticky="nsew")
            else:
                frame.grid(row=2, column=i-3, padx=10, pady=5, sticky="nsew")
            
            # Menu name
            name_label = tk.Label(frame, text=menu["name"], 
                                font=('Helvetica', 14), 
                                fg='#2d1a0c', bg='white')
            name_label.pack()
            
            # Description
            desc_label = tk.Label(frame, text=menu["desc"], 
                                font=('Helvetica', 10), 
                                fg='#5a3825', bg='white')
            desc_label.pack()
            
            # Price dengan format Rupiah yang benar
            price_label = tk.Label(frame, text=self.format_rupiah(menu["price"]), 
                                 font=('Helvetica', 12, 'bold'), 
                                 fg='#8B4513', bg='white')
            price_label.pack(pady=(5, 10))
            
            # Add button - menggunakan tk.Button biasa
            add_btn = tk.Button(frame, text="+ Tambah", 
                              font=('Helvetica', 10, 'bold'),
                              bg='#8B4513', fg='white',
                              activebackground='#6B3410',
                              activeforeground='white',
                              command=lambda m=menu: self.add_to_cart(m))
            add_btn.pack()
        
        # Configure grid weights
        for i in range(3):
            menu_frame.columnconfigure(i, weight=1)
        
        # Separator
        separator3 = tk.Frame(self.root, height=2, bg='#cccccc')
        separator3.pack(fill='x', padx=20, pady=15)
        
        # Cart section
        cart_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=10)
        cart_frame.pack(fill='x')
        
        cart_label = tk.Label(cart_frame, text="KERANJANG BELANJA", 
                            font=('Helvetica', 16, 'bold'), 
                            fg='#2d1a0c', bg='#f0f0f0')
        cart_label.pack()
        
        # Cart text area
        self.cart_text = tk.Text(cart_frame, height=5, width=70, state="disabled", 
                               bg="#FAF0E6", font=('Helvetica', 10), relief='solid', bd=1)
        self.cart_text.pack(pady=10, padx=10)
        self.cart_text.config(state="normal")
        self.cart_text.insert("1.0", "Keranjang masih kosong...\n")
        self.cart_text.config(state="disabled")
        
        # Total label
        self.total_label = tk.Label(cart_frame, text="Total: Rp 0", 
                                  font=('Helvetica', 14, 'bold'), 
                                  fg='#8B4513', bg='#f0f0f0')
        self.total_label.pack(pady=5)
        
        # Buttons frame
        btn_frame = tk.Frame(cart_frame, bg='#f0f0f0')
        btn_frame.pack(pady=10)
        
        # Buttons - menggunakan tk.Button biasa dengan emoji
        checkout_btn = tk.Button(btn_frame, text="💳 Checkout", 
                               font=('Helvetica', 10, 'bold'),
                               bg='#228B22', fg='white',
                               activebackground='#006400',
                               activeforeground='white',
                               command=self.checkout)
        checkout_btn.grid(row=0, column=0, padx=5)
        
        reset_btn = tk.Button(btn_frame, text="🔄 Reset", 
                            font=('Helvetica', 10, 'bold'),
                            bg='#FF8C00', fg='white',
                            activebackground='#CC7000',
                            activeforeground='white',
                            command=self.reset_cart)
        reset_btn.grid(row=0, column=1, padx=5)
        
        exit_btn = tk.Button(btn_frame, text="❌ Keluar", 
                           font=('Helvetica', 10, 'bold'),
                           bg='#B22222', fg='white',
                           activebackground='#8B0000',
                           activeforeground='white',
                           command=self.root.quit)
        exit_btn.grid(row=0, column=2, padx=5)
    
    def add_to_cart(self, item):
        self.cart.append(item)
        self.total += item["price"]
        self.update_cart_display()
        messagebox.showinfo("Berhasil", f"{item['name']} ditambahkan ke keranjang!")
    
    def update_cart_display(self):
        self.cart_text.config(state="normal")
        self.cart_text.delete("1.0", "end")
        
        if not self.cart:
            self.cart_text.insert("1.0", "Keranjang masih kosong...\n")
        else:
            for i, item in enumerate(self.cart):
                self.cart_text.insert("end", f"{i+1}. {item['name']} - {self.format_rupiah(item['price'])}\n")
        
        self.cart_text.config(state="disabled")
        self.total_label.config(text=f"Total: {self.format_rupiah(self.total)}")
    
    def reset_cart(self):
        self.cart = []
        self.total = 0
        self.update_cart_display()
        messagebox.showinfo("Reset", "Keranjang telah direset!")
    
    def checkout(self):
        if not self.cart:
            messagebox.showerror("Error", "Keranjang masih kosong!")
            return
        
        order_details = "\n".join([f"{i+1}. {item['name']} - {self.format_rupiah(item['price'])}" 
                                 for i, item in enumerate(self.cart)])
        
        response = messagebox.askyesno(
            "Konfirmasi Pesanan",
            f"📋 Detail Pesanan:\n\n{order_details}\n\n"
            f"💵 Total: {self.format_rupiah(self.total)}\n\n"
            "Lanjutkan pembayaran?"
        )
        
        if response:
            messagebox.showinfo(
                "Terima kasih!",
                "Pesanan Anda sedang diproses. Silakan menunggu dan nikmati momen santai di Cafe Lofi! ☕"
            )
            self.reset_cart()

if __name__ == "__main__":
    root = tk.Tk()
    app = CafeLofiApp(root)
    root.mainloop()