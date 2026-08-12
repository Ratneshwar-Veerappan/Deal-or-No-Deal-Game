import random
import tkinter as tk
from tkinter import messagebox

class DealOrNoDealApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Deal or No Deal")
        self.root.geometry("1000x700")
        self.root.configure(bg="#1e1e2e")

        
        self.amounts = [
            0.01, 1, 5, 10, 25, 50, 75, 100, 200, 300, 400, 500, 750,
            1000, 5000, 10000, 25000, 50000, 75000, 100000, 200000,
            300000, 400000, 500000, 750000, 1000000
        ]
        
        self.shuffled_amounts = self.amounts.copy()
        random.shuffle(self.shuffled_amounts)

       
        self.briefcases = {i + 1: self.shuffled_amounts[i] for i in range(26)}
        self.remaining_amounts = self.amounts.copy()
        
        self.user_briefcase = None
        self.cases_to_open_in_round = 6
        self.cases_opened_this_round = 0

        self.setup_ui()

    def setup_ui(self):
        
        self.status_label = tk.Label(
            self.root, 
            text="Welcome! Choose your personal briefcase (1-26).", 
            font=("Helvetica", 16, "bold"), 
            bg="#1e1e2e", 
            fg="#ffffff"
        )
        self.status_label.pack(pady=15)

       
        main_frame = tk.Frame(self.root, bg="#1e1e2e")
        main_frame.pack(expand=True, fill="both", padx=20, pady=10)

        
        self.left_board = tk.Frame(main_frame, bg="#1e1e2e")
        self.left_board.pack(side="left", fill="both", expand=True)

        
      
        self.center_board = tk.Frame(main_frame, bg="#1e1e2e")
        self.center_board.pack(side="left", fill="both", expand=True, padx=10)

        
      
        self.right_board = tk.Frame(main_frame, bg="#1e1e2e")
        self.right_board.pack(side="right", fill="both", expand=True)

        self.amount_labels = {}
        self.case_buttons = {}

       
      
        for amt in self.amounts[:13]:
            lbl = tk.Label(
                self.left_board, text=f"${amt:,.2f}" if amt < 1 else f"${amt:,}",
                font=("Helvetica", 11, "bold"), bg="#f39c12", fg="#ffffff", width=14, pady=3
            )
            lbl.pack(pady=2)
            self.amount_labels[amt] = lbl

        
    
        for amt in self.amounts[13:]:
            lbl = tk.Label(
                self.right_board, text=f"${amt:,}",
                font=("Helvetica", 11, "bold"), bg="#f39c12", fg="#ffffff", width=14, pady=3
            )
            lbl.pack(pady=2)
            self.amount_labels[amt] = lbl

        
      
        for i in range(1, 27):
            btn = tk.Button(
                self.center_board, text=str(i), font=("Helvetica", 12, "bold"),
                bg="#3498db", fg="#ffffff", width=6, height=2,
                command=lambda case_num=i: self.case_clicked(case_num)
            )
            row = (i - 1) // 5
            col = (i - 1) % 5
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.case_buttons[i] = btn

    def case_clicked(self, case_num):
        
      
        if self.user_briefcase is None:
            self.user_briefcase = case_num
            self.case_buttons[case_num].config(state="disabled", bg="#9b59b6", text=f"YOURS\n#{case_num}")
            self.status_label.config(text=f"Your briefcase is #{case_num}. Now open {self.cases_to_open_in_round} cases!")
            return

        
        val = self.briefcases[case_num]
        self.remaining_amounts.remove(val)
        
        
        self.amount_labels[val].config(bg="#7f8c8d", fg="#bdc3c7")
        
        
        self.case_buttons[case_num].config(state="disabled", bg="#34495e", text="OPEN")

        self.cases_opened_this_round += 1
        remaining_in_round = self.cases_to_open_in_round - self.cases_opened_this_round

        if remaining_in_round > 0:
            self.status_label.config(text=f"Opened ${val:,.2f}! Pick {remaining_in_round} more briefcase(s).")
        else:
            self.banker_offer()

    def banker_offer(self):
      
        average = sum(self.remaining_amounts) / len(self.remaining_amounts)
        offer = int(average * 0.85)  

        answer = messagebox.askyesno(
            "The Banker is Calling!", 
            f"The Banker offers you:\n\n${offer:,}\n\nDo you accept? (DEAL or NO DEAL)"
        )

        if answer:  
            your_val = self.briefcases[self.user_briefcase]
            messagebox.showinfo(
                "DEAL!", 
                f"You took the deal for ${offer:,}!\n\nYour original briefcase #{self.user_briefcase} had ${your_val:,.2f}."
            )
            self.root.destroy()
        else:  
            if len(self.remaining_amounts) <= 2:
                self.final_round()
            else:
                self.cases_to_open_in_round = max(1, self.cases_to_open_in_round - 1)
                self.cases_opened_this_round = 0
                self.status_label.config(
                    text=f"NO DEAL! Pick {self.cases_to_open_in_round} briefcase(s) to eliminate."
                )

    def final_round(self):
        your_val = self.briefcases[self.user_briefcase]
        messagebox.showinfo(
            "Game Over!", 
            f"No more offers left!\n\nYou win what was in your original briefcase #{self.user_briefcase}:\n\n${your_val:,.2f}"
        )
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = DealOrNoDealApp(root)
    root.mainloop()
