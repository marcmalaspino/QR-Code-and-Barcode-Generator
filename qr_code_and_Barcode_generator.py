from tkinter import *  
from tkinter import messagebox, filedialog  
import generator
 
def browse_directory():
    folder_selected = filedialog.askdirectory() 
    if folder_selected:
        loc.delete(0, END) 
        loc.insert(0, folder_selected)
          
def clear_fields():
    text.delete(0, END)
    loc.delete(0, END)
    name.delete(0, END)
    size.delete(0, END)
    code_type.set("")


def create_code(kind, overwrite):
    folder = loc.get().strip()
    file_name = name.get().strip()
    if kind == "QR Code":
        return generator.make_qr(text.get(), folder, file_name, size.get(), overwrite)
    return generator.make_barcode(text.get(), folder, file_name, overwrite)


def generateCode():
    kind = code_type.get()
    if kind not in ("QR Code", "Barcode"):
        messagebox.showerror("Error", "Please choose a code type: QR Code or Barcode.")
        return

    try:
        try:
            saved_path = create_code(kind, overwrite=False)
        except FileExistsError as e:
            if not messagebox.askyesno("File exists", f"{e} already exists. Overwrite it?"):
                return
            saved_path = create_code(kind, overwrite=True)
        messagebox.showinfo("Success", f"{kind} saved successfully at {saved_path}!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def batch_generate():
    kind = code_type.get()
    if kind not in ("QR Code", "Barcode"):
        messagebox.showerror("Error", "Please choose a code type: QR Code or Barcode.")
        return
    list_file = filedialog.askopenfilename(
        title="Choose a text file (one entry per line)",
        filetypes=[("Text files", "*.txt")]
    )

    if not list_file:
        return
    try:
        entries = generator.read_entries(list_file)
        created, skipped = generator.make_batch(entries, kind, loc.get().strip(), size.get())
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return

    summary = f"{len(created)} created, {len(skipped)} skipped."
    for number, entry, reason in skipped[:5]:
        summary += f"\n Entry {number}: {reason}"
    if len(skipped) > 5:
        summary += f"\n ...and {len(skipped) - 5} more"

    messagebox.showinfo("Batch finished", summary)

if __name__ == "__main__":

    win = Tk()
    win.title('QR Code and Barcode Generator')
    win.geometry('700x850') 
    win.config(bg='DarkTurquoise')
            
    headingFrame = Frame(win, bg="azure", bd=5)
    headingFrame.place(relx=0.15, rely=0.03, relwidth=0.7, relheight=0.1)
    headingLabel = Label(headingFrame, text="Generate QR Code or Barcode", bg='azure', font=('Times', 20, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)
    code_type = StringVar()
    code_type.set("")

    Frame1 = Frame(win, bg="DarkTurquoise") 
    Frame1.place(relx=0.1, rely=0.15, relwidth=0.8, relheight=0.1)
    label1 = Label(Frame1, text="Choose code Type:", bg="DarkTurquoise", fg='azure', font=('FiraMono', 14, 'bold'))
    label1.place(relx=0.05, rely=0.2, relheight=0.6)
    barcode_option = OptionMenu(Frame1, code_type, "QR Code", "Barcode")
    barcode_option.config(font=('FiraMono', 12)) 
    barcode_option.place(relx=0.6, rely=0.2, relwidth=0.35, relheight=0.6) 

    Frame2 = Frame(win, bg="DarkTurquoise") 
    Frame2.place(relx=0.1, rely=0.27, relwidth=0.8, relheight=0.15)
    label2 = Label(Frame2, text="Enter the text/URL:", bg="DarkTurquoise", fg='azure', font=('FiraMono', 14, 'bold'))
    label2.place(relx=0.05, rely=0.15, relheight=0.3)
    text = Entry(Frame2, font=('FiraMono', 14))
    text.place(relx=0.05, rely=0.5, relwidth=0.9, relheight=0.4)

    Frame3 = Frame(win, bg="DarkTurquoise")
    Frame3.place(relx=0.1, rely=0.45, relwidth=0.8, relheight=0.15)
    label3 = Label(Frame3, text="Select location to save:", bg="DarkTurquoise", fg='azure', font=('FiraMono', 14, 'bold'))
    label3.place(relx=0.05, rely=0.15, relheight=0.3)
    loc = Entry(Frame3, font=('FiraMono', 14))
    loc.place(relx=0.05, rely=0.5, relwidth=0.7, relheight=0.4)

    browseButton = Button(Frame3, text="Browse", command=browse_directory, font=('FiraMono', 12))
    browseButton.place(relx=0.78, rely=0.5, relwidth=0.15, relheight=0.4)

    Frame4 = Frame(win, bg="DarkTurquoise")
    Frame4.place(relx=0.1, rely=0.62, relwidth=0.8, relheight=0.12)
    label4 = Label(Frame4, text="Enter the name of the file:", bg="DarkTurquoise", fg='azure', font=('FiraMono', 14, 'bold'))
    label4.place(relx=0.05, rely=0.2, relheight=0.3)
    name = Entry(Frame4, font=('FiraMono', 14))
    name.place(relx=0.05, rely=0.6, relwidth=0.9, relheight=0.4)

    Frame5 = Frame(win, bg="DarkTurquoise")
    Frame5.place(relx=0.1, rely=0.75, relwidth=0.8, relheight=0.12)
    label5 = Label(Frame5, text="QR square size (1 to 40, blank = 10):", bg="DarkTurquoise", fg='azure', font=('FiraMono', 14, 'bold'))
    label5.place(relx=0.05, rely=0.2, relheight=0.3)
    size = Entry(Frame5, font=('FiraMono', 14))
    size.place(relx=0.05, rely=0.6, relwidth=0.9, relheight=0.4)

    buttonGenerate = Button(win, text="Generate", font=('FiraMono', 15), command=generateCode)
    buttonGenerate.place(relx=0.1, rely=0.9, relwidth=0.25, relheight=0.05)

    buttonBatch = Button(win, text="Batch", font=('FiraMono', 15), command=batch_generate)
    buttonBatch.place(relx=0.375, rely=0.9, relwidth=0.25, relheight=0.05)

    buttonClear = Button(win, text="Clear All", font=('FiraMono', 15), command=clear_fields)
    buttonClear.place(relx=0.65, rely=0.9, relwidth=0.25, relheight=0.05)

    win.mainloop() 