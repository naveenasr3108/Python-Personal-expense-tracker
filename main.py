import ttkbootstrap as ttk
from gui import BudgetIQGUI

root = ttk.Window(themename="flatly")

app = BudgetIQGUI(root)

root.mainloop()