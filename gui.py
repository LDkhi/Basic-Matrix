import tkinter as tk
from tkinter import ttk, messagebox
from calc import matrix_in, matrix_rank, transp_matrix, matrix_det, inverse_matrix

bfont = ("Arial", 14, "bold")
nfont = ("Arial", 11, "bold")
light_grey = "#D3D3D3"

root = tk.Tk()
root.title("Ma trận cơ bản")
root.geometry("480x520")
root.configure(bg=light_grey)

tk.Label(root, text="Ma trận cơ bản", font=bfont, bg=light_grey).pack(pady=(15, 5))

khung = tk.Frame(root, bg=light_grey)
khung.pack(padx=20, pady=10, fill="both", expand=True)
khung.columnconfigure(0, minsize=145)
khung.columnconfigure(1, weight=1)
khung.rowconfigure((1, 2, 3), weight=1)

tk.Label(khung, text="Nhập cỡ:", font=nfont, bg=light_grey).grid(row=0, column=0, sticky="w", pady=5)
khung_co = tk.Frame(khung, bg=light_grey)
khung_co.grid(row=0, column=1, sticky="w", padx=10)

entry_hang = tk.Entry(khung_co, width=4, font=("Arial", 11), justify="center")
entry_hang.insert(0, "3")
entry_hang.pack(side="left")

tk.Label(khung_co, text=" x ", font=nfont, bg=light_grey).pack(side="left")

entry_cot = tk.Entry(khung_co, width=4, font=("Arial", 11), justify="center")
entry_cot.insert(0, "3")
entry_cot.pack(side="left")

tk.Label(khung, text="Nhập ma trận:", font=nfont, bg=light_grey).grid(row=1, column=0, sticky="nw", pady=10)
lbl_rank = tk.Label(khung, text="rank:", font=nfont, bg=light_grey)
lbl_rank.grid(row=2, column=0, sticky="w", pady=5)
lbl_det = tk.Label(khung, text="det:", font=nfont, bg=light_grey, wraplength=150, justify="left")
lbl_det.grid(row=3, column=0, sticky="w", pady=5)

o_ma_tran = tk.Frame(khung, bg="white", bd=2, relief="solid", padx=8, pady=8)
o_ma_tran.grid(row=1, column=1, rowspan=3, sticky="nsew", padx=10, pady=5)
danh_sach_o = []


def tao_o():
    try:
        r, c = int(entry_hang.get()), int(entry_cot.get())
        if not (1 <= r <= 8 and 1 <= c <= 8):
            raise ValueError
    except ValueError:
        messagebox.showerror("Lỗi", "Nhập kích cỡ từ 1 đến 8!")
        return

    for widget in o_ma_tran.winfo_children():
        widget.destroy()
    danh_sach_o.clear()

    for k in range(8):
        o_ma_tran.rowconfigure(k, weight=1 if k < r else 0)
        o_ma_tran.columnconfigure(k, weight=1 if k < c else 0)

    for i in range(r):
        hang = []
        for j in range(c):
            e = tk.Entry(o_ma_tran, width=4, font=("Arial", 11), justify="center", bd=1, relief="solid")
            e.grid(row=i, column=j, sticky="nsew", padx=3, pady=3)
            hang.append(e)
        danh_sach_o.append(hang)


def tinh_toan():
    if not danh_sach_o:
        return
    r, c = len(danh_sach_o), len(danh_sach_o[0])
    try:
        m = [[float(e.get()) for e in hang] for hang in danh_sach_o]
    except ValueError:
        messagebox.showerror("Lỗi", "Tất cả phần tử phải là số và không để trống!")
        return

    lbl_rank.config(text=f"rank: {matrix_rank(m, r, c)}")
    lbl_chuyen_vi.config(text=matrix_in(transp_matrix(m, r, c)), fg="black")

    try:
        lbl_det.config(text=f"det: {matrix_det(m, r, c)}")
    except ValueError as e:
        lbl_det.config(text=f"det: {e}")

    try:
        lbl_nghich_dao.config(text=matrix_in(inverse_matrix(m, r, c)), fg="black")
    except ValueError as e:
        lbl_nghich_dao.config(text=str(e), fg="red")


tk.Button(khung_co, text="Tạo ô", font=("Arial", 9), command=tao_o).pack(side="left", padx=(10, 4))
tk.Button(khung_co, text="Tính", font=("Arial", 9, "bold"), bg="#4CAF50", fg="white", command=tinh_toan).pack(side="left")

khung_duoi = tk.Frame(root, bg=light_grey)
khung_duoi.pack(pady=(5, 15), padx=20, fill="both", expand=True)

notebook = ttk.Notebook(khung_duoi)
notebook.pack(fill="both", expand=True)

tab_chuyen_vi = tk.Frame(notebook, bg="white")
tab_nghich_dao = tk.Frame(notebook, bg="white")
notebook.add(tab_chuyen_vi, text="     Aᵀ     ")
notebook.add(tab_nghich_dao, text="    A⁻¹    ")

lbl_chuyen_vi = tk.Label(tab_chuyen_vi, text="(Kết quả Aᵀ)", font=("Consolas", 12), bg="white", fg="grey")
lbl_chuyen_vi.pack(expand=True, fill="both")

lbl_nghich_dao = tk.Label(tab_nghich_dao, text="(Kết quả A⁻¹)", font=("Consolas", 12), bg="white", fg="grey")
lbl_nghich_dao.pack(expand=True, fill="both")

tao_o()
root.mainloop()
