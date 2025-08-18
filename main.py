import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
from arbol import ArbolB
from proveedores import Proveedor

AZUL_MARINO = "#0a1931"
AZUL_BOTON = "#185adb"
AZUL_BOTON_HOVER = "#1e2746"
TEXTO_BLANCO = "#ffffff"
TEXTO_GRIS = "#a5a5a5"
FONDO_INPUT = "#e7eaf6"
FUENTE_TITULO = ("Segoe UI", 36, "bold")
FUENTE_SOMBRA = ("Segoe UI", 36, "bold")
FUENTE_BOTON = ("Segoe UI", 15, "bold")
FUENTE_NORMAL = ("Segoe UI", 12)
FUENTE_FOOTER = ("Segoe UI", 10)

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Plataforma de Servicios Locales")
        self.root.state('zoomed')
        self.root.configure(bg=AZUL_MARINO)
        self.arbol = ArbolB(2)
        self.lista = []
        self.precargar_datos()
        self.create_widgets()
        self.animar_titulo()

    def create_widgets(self):
        self.sombra = tk.Label(self.root, text="Plataforma de Servicios Locales", bg=AZUL_MARINO, fg="#000000", font=FUENTE_SOMBRA)
        self.sombra.place(relx=0.5, y=65, anchor="center")
        self.titulo = tk.Label(self.root, text="Plataforma de Servicios Locales", bg=AZUL_MARINO, fg=TEXTO_BLANCO, font=FUENTE_TITULO)
        self.titulo.place(relx=0.5, y=60, anchor="center")
        self.frame = tk.Frame(self.root, bg=AZUL_MARINO)
        self.frame.place(relx=0.5, rely=0.5, anchor="center")
        botones = [
            ("Registrar proveedor", self.registrar_proveedor),
            ("Buscar por tipo de servicio", self.buscar_por_servicio),
            ("Listar proveedores ordenados", self.listar_proveedores),
            ("Salir", self.root.quit)
        ]
        self.btns = []
        for i, (texto, comando) in enumerate(botones):
            btn = tk.Button(
                self.frame, text=texto, command=comando,
                bg=AZUL_BOTON, fg=TEXTO_BLANCO, activebackground=AZUL_BOTON_HOVER,
                activeforeground=TEXTO_BLANCO, font=FUENTE_BOTON, bd=0, relief="flat", width=30, height=2, cursor="hand2",
                highlightthickness=0
            )
            btn.grid(row=i, column=0, pady=18, padx=10, sticky="ew")
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=AZUL_BOTON_HOVER))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=AZUL_BOTON))
            self.btns.append(btn)
        self.footer = tk.Label(self.root, text="© 2025 Plataforma de Servicios Locales", bg=AZUL_MARINO, fg=TEXTO_GRIS, font=FUENTE_FOOTER)
        self.footer.pack(side="bottom", pady=10)

    def animar_titulo(self):
        def mover():
            self.sombra.place_configure(y=67)
            self.root.after(800, lambda: self.sombra.place_configure(y=65))
        self.root.after(800, mover)

    def ocultar_menu(self):
        self.sombra.place_forget()
        self.titulo.place_forget()
        self.frame.place_forget()
        self.footer.pack_forget()

    def mostrar_menu(self):
        self.sombra.place(relx=0.5, y=65, anchor="center")
        self.titulo.place(relx=0.5, y=60, anchor="center")
        self.frame.place(relx=0.5, rely=0.5, anchor="center")
        self.footer.pack(side="bottom", pady=10)

    def registrar_proveedor(self):
        self.ocultar_menu()
        top = tk.Toplevel(self.root)
        top.title("Registrar proveedor")
        top.configure(bg=AZUL_MARINO)
        top.state('zoomed')
        top.grab_set()
        top.resizable(True, True)
        def cerrar():
            top.destroy()
            self.mostrar_menu()
        labels = ["ID único:", "Nombre:", "Servicio:", "Calificación (1-5):"]
        entries = []
        for i, texto in enumerate(labels):
            lbl = tk.Label(top, text=texto, bg=AZUL_MARINO, fg=TEXTO_BLANCO, font=FUENTE_NORMAL)
            lbl.place(x=500, y=180 + i*80)
            entry = tk.Entry(top, font=FUENTE_NORMAL, bg=FONDO_INPUT, fg="#222", relief="flat", highlightthickness=1, highlightbackground=AZUL_BOTON)
            entry.place(x=700, y=180 + i*80, width=250, height=38)
            entries.append(entry)
        def guardar():
            try:
                Id = int(entries[0].get())
                if any(p.Id == Id for p in self.lista):
                    messagebox.showerror("Error", "El ID ya existe", parent=top)
                    return
                Nombre = entries[1].get().strip()
                Servicio = entries[2].get().strip()
                Calificacion = int(entries[3].get())
                if not Nombre or not Servicio:
                    messagebox.showerror("Error", "Campos vacíos", parent=top)
                    return
                if Calificacion < 1 or Calificacion > 5:
                    messagebox.showerror("Error", "Calificación fuera de rango", parent=top)
                    return
                proveedor = Proveedor(Id, Nombre, Servicio, Calificacion)
                self.arbol.insertar(proveedor)
                self.lista.append(proveedor)
                messagebox.showinfo("Éxito", "Proveedor registrado correctamente", parent=top)
                cerrar()
            except Exception:
                messagebox.showerror("Error", "Datos inválidos", parent=top)
        btn_guardar = tk.Button(top, text="Guardar", command=guardar, bg=AZUL_BOTON, fg=TEXTO_BLANCO, font=FUENTE_BOTON, bd=0, relief="flat", width=13, height=1, cursor="hand2")
        btn_guardar.place(x=600, y=550)
        btn_guardar.bind("<Enter>", lambda e: btn_guardar.config(bg=AZUL_BOTON_HOVER))
        btn_guardar.bind("<Leave>", lambda e: btn_guardar.config(bg=AZUL_BOTON))
        btn_cancelar = tk.Button(top, text="Volver", command=cerrar, bg=TEXTO_GRIS, fg="#222", font=FUENTE_BOTON, bd=0, relief="flat", width=13, height=1, cursor="hand2")
        btn_cancelar.place(x=800, y=550)

    def buscar_por_servicio(self):
        self.ocultar_menu()
        top = tk.Toplevel(self.root)
        top.title("Buscar por servicio")
        top.configure(bg=AZUL_MARINO)
        top.state('zoomed')
        top.grab_set()
        top.resizable(True, True)
        def cerrar():
            top.destroy()
            self.mostrar_menu()
        lbl = tk.Label(top, text="Ingrese servicio a buscar:", bg=AZUL_MARINO, fg=TEXTO_BLANCO, font=FUENTE_BOTON)
        lbl.place(x=500, y=250)
        entry = tk.Entry(top, font=FUENTE_BOTON, bg=FONDO_INPUT, fg="#222", relief="flat", highlightthickness=1, highlightbackground=AZUL_BOTON)
        entry.place(x=800, y=250, width=250, height=38)
        txt = tk.Text(top, width=80, height=15, font=FUENTE_NORMAL, bg=FONDO_INPUT, fg="#222", relief="flat", bd=0)
        txt.place(x=400, y=350)
        def buscar():
            servicio = entry.get().strip()
            if not servicio:
                txt.delete("1.0", tk.END)
                txt.insert("1.0", "Ingrese un servicio para buscar.")
                return
            encontrados_arbol = self.arbol.buscar_por_servicio(servicio)
            encontrados_lista = [p for p in self.lista if p.Servicio.lower() == servicio.lower()]
            resultado = ""
            if encontrados_arbol:
                resultado += "--- Resultados con Árbol B ---\n"
                for p in encontrados_arbol:
                    resultado += f"ID:{p.Id} | Nombre:{p.Nombre} | Servicio:{p.Servicio} | Calificación:{p.Calificacion}\n"
            if encontrados_lista:
                resultado += "--- Resultados con Lista Desordenada ---\n"
                for p in encontrados_lista:
                    resultado += f"ID:{p.Id} | Nombre:{p.Nombre} | Servicio:{p.Servicio} | Calificación:{p.Calificacion}\n"
            if not encontrados_arbol and not encontrados_lista:
                resultado = "No se encontraron proveedores."
            txt.delete("1.0", tk.END)
            txt.insert("1.0", resultado)
        btn_buscar = tk.Button(top, text="Buscar", command=buscar, bg=AZUL_BOTON, fg=TEXTO_BLANCO, font=FUENTE_BOTON, bd=0, relief="flat", width=13, height=1, cursor="hand2")
        btn_buscar.place(x=1100, y=250)
        btn_buscar.bind("<Enter>", lambda e: btn_buscar.config(bg=AZUL_BOTON_HOVER))
        btn_buscar.bind("<Leave>", lambda e: btn_buscar.config(bg=AZUL_BOTON))
        btn_volver = tk.Button(top, text="Volver", command=cerrar, bg=TEXTO_GRIS, fg="#222", font=FUENTE_BOTON, bd=0, relief="flat", width=13, height=1, cursor="hand2")
        btn_volver.place(x=800, y=700)

    def listar_proveedores(self):
        self.ocultar_menu()
        win = tk.Toplevel(self.root)
        win.title("Listar proveedores")
        win.configure(bg=AZUL_MARINO)
        win.state('zoomed')
        win.grab_set()
        win.resizable(True, True)
        criterio = tk.StringVar(value="Nombre")
        style = ttk.Style(win)
        style.theme_use("clam")
        style.configure("Treeview", background=FONDO_INPUT, foreground="#222", rowheight=32, fieldbackground=FONDO_INPUT, font=FUENTE_NORMAL)
        style.configure("Treeview.Heading", background=AZUL_BOTON, foreground=TEXTO_BLANCO, font=FUENTE_BOTON)
        style.map("Treeview", background=[("selected", AZUL_BOTON_HOVER)])
        frame = tk.Frame(win, bg=AZUL_MARINO)
        frame.pack(padx=10, pady=10, fill="x")
        tk.Label(frame, text="Ordenar por:", bg=AZUL_MARINO, fg=TEXTO_BLANCO, font=FUENTE_NORMAL).pack(side="left")
        cb = ttk.Combobox(frame, textvariable=criterio, values=["Nombre", "Calificacion"], width=15, font=FUENTE_NORMAL, state="readonly")
        cb.pack(side="left", padx=10)
        cb.current(0)
        cols = ("ID", "Nombre", "Servicio", "Calificación")
        tree = ttk.Treeview(win, columns=cols, show="headings", height=18)
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=300)
        tree.pack(padx=20, pady=20, fill="both", expand=True)
        def mostrar(*args):
            proveedores = self.obtener_proveedores_ordenados(criterio.get())
            for row in tree.get_children():
                tree.delete(row)
            for p in proveedores:
                tree.insert("", "end", values=(p.Id, p.Nombre, p.Servicio, p.Calificacion))
        cb.bind("<<ComboboxSelected>>", mostrar)
        mostrar()
        def ver_detalle(event):
            item = tree.focus()
            if not item:
                return
            vals = tree.item(item, "values")
            detalle = f"ID: {vals[0]}\nNombre: {vals[1]}\nServicio: {vals[2]}\nCalificación: {vals[3]}"
            messagebox.showinfo("Detalle del proveedor", detalle, parent=win)
        tree.bind("<Double-1>", ver_detalle)
        btn_volver = tk.Button(win, text="Volver", command=lambda: [win.destroy(), self.mostrar_menu()], bg=TEXTO_GRIS, fg="#222", font=FUENTE_BOTON, bd=0, relief="flat", width=13, height=1, cursor="hand2")
        btn_volver.pack(pady=10)

    def obtener_proveedores_ordenados(self, criterio):
        proveedores = list(self.lista)
        if criterio == "Nombre":
            proveedores.sort(key=lambda p: p.Nombre.lower())
        elif criterio == "Calificacion":
            proveedores.sort(key=lambda p: p.Calificacion, reverse=True)
        return proveedores

    def precargar_datos(self):
        datos = [
            (1,"Ana","Electricista",5),
            (2,"Luis","Plomero",4),
            (3,"Carlos","Programador",5),
            (4,"Marta","Carpintero",3),
            (5,"Pedro","Diseñador",4),
            (6,"Elena","Albañil",5),
            (7,"Raúl","Electricista",2),
            (8,"Lucía","Plomero",5),
            (9,"Jorge","Programador",3),
            (10,"Sofía","Diseñador",4)
        ]
        for d in datos:
            p = Proveedor(*d)
            self.arbol.insertar(p)
            self.lista.append(p)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()