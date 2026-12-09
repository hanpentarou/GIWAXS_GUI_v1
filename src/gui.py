
from PIL import Image
from PIL import ImageTk
from tkinter import ttk

import os
import numpy as np
import traceback

from analysis_engine import (
    run_analysis,
    run_batch_analysis
)

import tkinter as tk

from tkinter import (
    filedialog,
    messagebox,
    simpledialog
)

from path_utils import BASE_DIR


class GIWAXSGUI:

    def __init__(
        self,
        root
    ):

        self.filename = ""

        os.makedirs(
            os.path.join(
                BASE_DIR,
                "output"
            ),
            exist_ok=True
        )

        self.foldername = ""

        self.current_output_dir = os.path.join(
            BASE_DIR,
            "output",
            "_temp"
        )
   
        self.root = root

        try:

            self.root.iconbitmap(
                os.path.join(
                    BASE_DIR,
                    "giwaxs.ico"
                )
            )

        except Exception:

            pass

        try:

            icon = tk.PhotoImage(
                file=os.path.join(
                    BASE_DIR,
                    "giwaxs.png"
                )
            )

            self.root.iconphoto(
                True,
                icon
            )

        except Exception:

            pass 

        self.root.title(
            "GIWAXS Analyzer v1.2"
        )

        self.root.state(
            "zoomed"
        )

        self.root.geometry(
            "1500x800"
        )

        self.filename = ""

        self.left_frame = tk.Frame(
            self.root
        )

        self.left_notebook = ttk.Notebook(
            self.left_frame
        )

        self.left_notebook.pack(
            fill=tk.BOTH,
            expand=True
        )        

        self.left_frame.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            padx=10,
            pady=10
        )

        self.control_tab = tk.Frame(
            self.left_notebook
        )

        self.control_canvas = tk.Canvas(
            self.control_tab,
            highlightthickness=0
        )

        self.control_scrollbar = ttk.Scrollbar(
            self.control_tab,
            orient="vertical",
            command=self.control_canvas.yview
        )

        self.control_canvas.configure(
            yscrollcommand=self.control_scrollbar.set
        )

        self.control_scrollbar.pack(
            side="right",
            fill="y"
        )

        self.control_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollable_frame = tk.Frame(
            self.control_canvas
        )

        self.canvas_window = self.control_canvas.create_window(
            (0, 0),
         window=self.scrollable_frame,
            anchor="nw"
        )

        self.scrollable_frame.bind(
            "<Configure>",
            lambda event: self.control_canvas.configure(
                scrollregion=self.control_canvas.bbox("all")
            )
        )

        self.control_canvas.bind(
            "<Configure>",
            lambda event: self.control_canvas.itemconfigure(
                self.canvas_window,
                width=event.width
            )
        )

        def bind_mousewheel(event):
            self.control_canvas.bind_all(
                "<MouseWheel>",
                self.on_control_mousewheel
        )

        def unbind_mousewheel(event):
            self.control_canvas.unbind_all(
                "<MouseWheel>"
            )

        self.control_canvas.bind(
            "<Enter>",
            bind_mousewheel
        )

        self.control_canvas.bind(
            "<Leave>",
            unbind_mousewheel
        )    

        self.results_tab = tk.Frame(
            self.left_notebook
        )

        self.log_tab = tk.Frame(
            self.left_notebook
        )

        self.left_notebook.add(
            self.control_tab,
            text="Control"
        )

        self.left_notebook.add(
            self.results_tab,
            text="Results"
        )

        self.left_notebook.add(
            self.log_tab,
            text="Log"
        )

        self.param_frame = tk.LabelFrame(
            self.scrollable_frame,
            text="Analysis Parameters"
        )

        self.param_frame.pack(
            fill="x",
            pady=5
        )

        self.single_frame = tk.LabelFrame(
            self.scrollable_frame,
            text="Single Analysis"
        )

        self.single_frame.pack(
            fill="x",
            pady=5
        )

        self.batch_frame = tk.LabelFrame(
            self.scrollable_frame,
            text="Batch Analysis"
        )

        self.batch_frame.pack(
            fill="x",
            pady=5
        )

        self.right_frame = tk.Frame(
            self.root
        )

        self.right_frame.pack(
            side=tk.RIGHT,
            fill=tk.BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        self.create_widgets()

        self.notebook = ttk.Notebook(
            self.right_frame
        )

        self.notebook.pack(
            fill=tk.BOTH,
            expand=True
        )        

        self.background_tab = tk.Frame(
            self.notebook
        )

        self.corrected_tab = tk.Frame(
            self.notebook
        )

        self.fit_tab = tk.Frame(
            self.notebook
        )

        self.component_tab = tk.Frame(
            self.notebook
        )

        self.parameter_tab = tk.Frame(
            self.notebook
        )

        self.residual_tab = tk.Frame(
            self.notebook
        )   

        self.area_tab = tk.Frame(
            self.notebook
        )

        self.notebook.add(
            self.background_tab,
            text="Background"
        )

        self.notebook.add(
            self.corrected_tab,
            text="Corrected"
        )

        self.notebook.add(
            self.fit_tab,
            text="Peak Fit"
        )

        self.notebook.add(
            self.component_tab,
            text="Components"
        )

        self.notebook.add(
            self.parameter_tab,
            text="Parameters"
        )

        self.notebook.add(
            self.residual_tab,
            text="Residual"
        )

        self.notebook.add(
            self.area_tab,
            text="Area Distribution"
        )

        self.background_label = tk.Label(
            self.background_tab
        )

        self.background_label.pack()

        self.corrected_label = tk.Label(
            self.corrected_tab
        )

        self.corrected_label.pack()

        self.fit_label = tk.Label(
            self.fit_tab
        )

        self.fit_label.pack()

        self.component_label = tk.Label(
            self.component_tab
        )

        self.component_label.pack()

        self.parameter_label = tk.Label(
            self.parameter_tab,
            justify="left",
            anchor="nw",
            font=("Segoe UI", 12)
        )

        self.parameter_label.pack(
            anchor="nw",
            padx=20,
            pady=20
        )        

        self.residual_label = tk.Label(
            self.residual_tab
        )

        self.residual_label.pack()

        self.area_label = tk.Label(
            self.area_tab
        )

        self.area_label.pack()              

        self.table = ttk.Treeview(

            self.results_tab,

            columns=(
                "Peak",
                "Q",
                "d",
                "Area%"
            ),

            show="headings",

            height=4

        )

        self.table.heading(
            "Peak",
            text="Peak"
        )

        self.table.heading(
            "Q",
            text="Q"
        )

        self.table.heading(
            "d",
            text="d"
        )

        self.table.heading(
            "Area%",
            text="Area %"
        )

        self.table.pack(
            pady=10
        )

        self.summary_label = tk.Label(
            self.results_tab,
            text="",
            justify="left",
            anchor="w",
            font=("Segoe UI", 11)
        )

        self.summary_label.pack(
            fill="x",
            padx=10,
            pady=10
        )        

        self.table.column(
            "Peak",
            width=60,
            anchor="center"
        )

        self.table.column(
            "Q",
            width=100,
            anchor="center"
        )

        self.table.column(
            "d",
            width=100,
            anchor="center"
        )

        self.table.column(
            "Area%",
            width=100,
            anchor="center"
        )

        self.batch_summary_frame = tk.LabelFrame(
            self.results_tab,
            text="Batch Summary"
        )

        self.batch_summary_frame.pack(
            fill="x",
            pady=5
        )

        self.batch_table = ttk.Treeview(

            self.batch_summary_frame,

            columns=(
                "Sample",
                "R2",
                "Peaks"
            ),

            show="headings",

            height=2
        )

        self.batch_table.heading(
            "Sample",
            text="Sample"
        )

        self.batch_table.heading(
            "R2",
            text="R²"
        )

        self.batch_table.heading(
            "Peaks",
            text="Peaks"
        )

        self.batch_table.column(
            "Sample",
            width=250
        )

        self.batch_table.column(
            "R2",
            width=80,
            anchor="center"
        )

        self.batch_table.column(
            "Peaks",
            width=80,
            anchor="center"
        )

        self.batch_table.pack(
            padx=5,
            pady=5
        )

        self.log_frame = tk.LabelFrame(
            self.log_tab,
            text="Processing Log"
        )

        self.log_frame.pack(
            fill="both",
            expand=True,
            pady=5
        )

        self.result_text = tk.Text(
            self.log_frame,
            height=5,
            width=60
        )

        self.result_text.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        menubar = tk.Menu(self.root)

        help_menu = tk.Menu(
            menubar,
            tearoff=0
        )

        help_menu.add_command(
            label="About",
            command=self.show_about
        )

        menubar.add_cascade(
            label="Help",
            menu=help_menu
        )

        self.root.config(
            menu=menubar
        )

    def on_control_mousewheel(self, event):

        self.control_canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )        

    def show_about(self):

        messagebox.showinfo(

            "About",

            "GIWAXS Analyzer v1.2\n\n"
            "SNIP + Spline Background Correction\n"
            "Multi-Pseudo-Voigt Fitting\n"
            "Batch Analysis Supported\n\n"
            "Developed by\n"
            "Yukito Hori"

            )                      

    def display_plots(self):

        plot_map = {

            "Raw_vs_BG.png":
                self.background_label,

            "Corrected.png":
                self.corrected_label,

            "Peak_Fit.png":
                self.fit_label,

            "Peak_Components.png":
                self.component_label,

            "Residual.png":
                self.residual_label,

            "Area_Distribution.png":
                self.area_label

        }

        for filename, label in plot_map.items():

            try:

                image = Image.open(

                    os.path.join(
                        self.current_output_dir,
                        filename
                    )

                )

                image.thumbnail(
                    (800, 500)
                )

                photo = ImageTk.PhotoImage(
                    image
                )

                label.image = photo

                label.config(
                    image=photo
                )

            except Exception as e:

                print(e)


    def create_widgets(self):

        tk.Label(
            self.param_frame,
            text="Q min"
        ).pack()

        self.q_min_var = tk.StringVar(
            value="0.18"
        )

        tk.Entry(

            self.param_frame,

            textvariable=self.q_min_var,

            width=10

        ).pack(
            pady=5
        )

        tk.Label(
            self.param_frame,
            text="Q max"
        ).pack()

        self.q_max_var = tk.StringVar(
            value="2.8"
        )

        tk.Entry(

            self.param_frame,

            textvariable=self.q_max_var,

            width=10

        ).pack(
            pady=5
        )

        tk.Label(
            self.param_frame,
            text="Background Method"
        ).pack()

        self.bg_method_var = tk.StringVar()

        self.bg_method_box = ttk.Combobox(

            self.param_frame,

            textvariable=self.bg_method_var,

            width=18,

            state="readonly"

        )

        self.bg_method_box["values"] = (
            "SNIP + Spline",
            "arPLS"
        )

        self.bg_method_box.set(
            "SNIP + Spline"
        )

        self.bg_method_box.pack(
            pady=5
        )

        self.bg_method_box.bind(
            "<<ComboboxSelected>>",
            self.toggle_lambda
        )

        self.arpls_frame = tk.LabelFrame(
            self.param_frame,
            text="arPLS Settings"
        )

        self.lambda_var = tk.StringVar(
            value="100000"
        )

        tk.Label(
            self.arpls_frame,
            text="Lambda"
        ).pack()

        self.lambda_entry = tk.Entry(
            self.arpls_frame,
            textvariable=self.lambda_var,
            width=12
        )

        self.lambda_entry.pack(
            pady=5
        ) 

        self.snip_frame = tk.LabelFrame(
            self.param_frame,
            text="SNIP Settings"
        )

        self.snip_frame.pack(
            fill="x",
            pady=5
        )

        tk.Label(
            self.snip_frame,
            text="Smooth Scale"
        ).pack()

        self.smooth_var = tk.StringVar(
            value="5e4"
        )

        self.smooth_box = ttk.Combobox(
            self.snip_frame,
            textvariable=self.smooth_var,
            width=12
        )

        self.smooth_box["values"] = (
            "1e4",
            "3e4",
            "5e4",
            "1e5",
            "3e5"
        )

        self.smooth_box.pack(
            pady=5
        )

        tk.Label(
            self.snip_frame,
            text="SNIP Window"
        ).pack()

        self.window_var = tk.StringVar(
            value="40"
        )

        self.window_box = ttk.Combobox(
            self.snip_frame,
            textvariable=self.window_var,
            width=10,
            state="readonly"
        )

        self.window_box["values"] = (
            "20",
            "40",
            "60",
            "80",
            "100"
        )

        self.window_box.pack(
            pady=5
        )   

        self.scale_label = tk.Label(
            self.param_frame,
            text="Scale"
        )

        self.scale_label.pack()

        self.scale_var = tk.StringVar()

        self.scale_box = ttk.Combobox(

            self.param_frame,

            textvariable=self.scale_var,

            width=10,

            state="readonly"

        )

        self.scale_box["values"] = (
            "Linear",
            "Log"
        )

        self.scale_box.set(
            "Linear"
        )

        self.scale_box.pack(
            pady=5
        )

        tk.Label(
            self.param_frame,
            text="Analysis Mode"
        ).pack()

        self.analysis_mode_var = tk.StringVar()

        self.analysis_mode_box = ttk.Combobox(

            self.param_frame,

            textvariable=self.analysis_mode_var,

            width=18,

            state="readonly"

        )

        self.analysis_mode_box["values"] = (

            "Global Analysis",

            "Single Peak Analysis"

        )

        self.analysis_mode_box.set(
            "Global Analysis"
        )

        self.analysis_mode_box.pack(
            pady=5
        )

        self.analysis_mode_box.bind(

            "<<ComboboxSelected>>",

            self.toggle_peak_range

        )

        self.peak_qmin_label = tk.Label(
            self.param_frame,
            text="Peak Q Min"
        )

        self.peak_qmin_label.pack()

        self.peak_qmin_var = tk.StringVar(
            value="0.18"
        )

        self.peak_qmin_entry = tk.Entry(

            self.param_frame,

            textvariable=self.peak_qmin_var,

            width=10

        )

        self.peak_qmin_entry.pack(
            pady=5
        )

        self.peak_qmax_label = tk.Label(
            self.param_frame,
            text="Peak Q Max"
        )

        self.peak_qmax_label.pack()

        self.peak_qmax_var = tk.StringVar(
            value="0.38"
        )

        self.peak_qmax_entry = tk.Entry(

            self.param_frame,

            textvariable=self.peak_qmax_var,

            width=10

        )

        self.peak_qmax_entry.pack(
            pady=5
        )

        tk.Button(

            self.batch_frame,

            text="Select Folder",

            width=30,

            command=self.select_folder

        ).pack(
            pady=5
        )

        self.folder_label = tk.Label(

            self.batch_frame,

            text="No folder selected"

        )

        self.folder_label.pack()        

        self.select_button =tk.Button(

            self.single_frame,

            text="Select Data File",

            width=30,

            command=self.select_file

        )

        self.select_button.pack(
            pady=15
        )

        self.file_label = tk.Label(

            self.single_frame,

            text="No file selected"

        )

        self.file_label.pack()

        self.run_button = tk.Button(

            self.single_frame,

            text="Run Analysis",

            width=30,

            command=self.run_analysis

        )

        self.run_button.pack(
            pady=15
        )

        self.save_button = tk.Button(

        self.single_frame,

            text="Save Result As...",

            width=30,

            command=self.save_result

        )

        self.save_button.pack(
            pady=5
        )

        self.batch_button = tk.Button(

            self.batch_frame,

            text="Run Batch Analysis",

            width=30,

            command=self.run_batch

        )

        self.batch_button.pack(
            pady=5
        )

        self.batch_save_button = tk.Button(

            self.batch_frame,

            text="Save Batch Result",

            width=30,

            command=self.save_batch_result

        )

        self.batch_save_button.pack(
            pady=5
        )          

        self.batch_summary_button = tk.Button(

            self.batch_frame,

            text="Open Batch Summary",

            width=30,

            command=self.open_batch_summary

        )

        self.batch_summary_button.pack(
            pady=5
        )

        self.open_button = tk.Button(

            self.scrollable_frame,

            text="Open Output Folder",

            width=30,

            command=self.open_output

        )

        self.open_button.pack(
            pady=15
        )

        self.toggle_peak_range()

        self.toggle_lambda()

    def toggle_lambda(self, event=None):

        method = self.bg_method_var.get()

        self.snip_frame.pack_forget()
        self.arpls_frame.pack_forget()

        if method == "arPLS":

            self.arpls_frame.pack(
                fill="x",
                pady=5,
                before=self.scale_label
            )

        else:

            self.snip_frame.pack(
                fill="x",
                pady=5,
                before=self.scale_label
            )

    def select_file(self):

        self.filename = filedialog.askopenfilename()

        self.file_label.config(
            text=os.path.basename(
                self.filename
            )
        )

    def select_folder(self):

        self.foldername = (
            filedialog.askdirectory()
        )

        if self.foldername:

            self.folder_label.config(

                text=os.path.basename(
                    self.foldername
                )   

            )

    def update_log(
        self,
        message
    ):

        self.result_text.insert(
            tk.END,
            message + "\n"
        )

        self.result_text.see(
            tk.END
        )

        self.root.update()

    def toggle_peak_range(
        self,
        event=None
    ):
        mode = (
            self.analysis_mode_var.get()
        )

        if mode == (
            "Single Peak Analysis"
        ):
            self.peak_qmin_label.pack()
            self.peak_qmin_entry.pack(
                pady=5
            )
            self.peak_qmax_label.pack()
            self.peak_qmax_entry.pack(
                pady=5
            )

        else:
            self.peak_qmin_label.pack_forget()
            self.peak_qmin_entry.pack_forget()
            self.peak_qmax_label.pack_forget()
            self.peak_qmax_entry.pack_forget()   

    def run_analysis(self):

        scale_type = self.scale_var.get()

        background_method = (
            self.bg_method_var.get()
        )

        analysis_mode = (
            self.analysis_mode_var.get()
        )

        peak_qmin = float(
            self.peak_qmin_var.get()
        )

        peak_qmax = float(
            self.peak_qmax_var.get()
        )

        if self.filename == "":

            messagebox.showerror(
                "Error",
                "Select a file first"
            )

            return

        self.run_button.config(
            state="disabled"
        )

        self.left_notebook.select(
            self.log_tab
        )

        self.result_text.delete(
            "1.0",
            tk.END
        )

        self.result_text.insert(
            tk.END,
            "Running analysis...\n"
        )

        self.root.update()

        try:

            q_min = float(
                self.q_min_var.get()
            )

            q_max = float(
                self.q_max_var.get()
            )

            smooth_scale = float(
                self.smooth_var.get()
            )

            window = int(
                self.window_var.get()
            )

            arpls_lambda = float(
                self.lambda_var.get()
            )

            if not np.isfinite(arpls_lambda) or arpls_lambda <= 0:
                raise ValueError(
                    "arPLS Lambda must be a positive finite number."
                )

            output_dir = os.path.join(
                BASE_DIR,
                "output",
                "_temp"
            )

            self.current_output_dir = output_dir            

            result = run_analysis(

                self.filename,

                q_min=q_min,

                q_max=q_max,

                window=window,

                smooth_scale=smooth_scale,

                scale_type=scale_type,

                background_method=background_method,

                arpls_lambda=arpls_lambda,

                analysis_mode=analysis_mode,

                peak_qmin=peak_qmin,

                peak_qmax=peak_qmax,

                log_callback=self.update_log,

                output_dir=output_dir

            )

            self.result_text.insert(

                tk.END,

                "\n\n"
                "====================\n"
                "Analysis Summary\n"
                "====================\n\n"

                f"Detected Peaks : {result['num_peaks']}\n\n"

                f"Main Peak Q : "
                f"{result['main_peak_q']:.4f}\n"

                f"Main Peak d : "
                f"{result['main_peak_d']:.3f} Å\n"

                f"Main Peak FWHM : "
                f"{result['main_peak_fwhm']:.4f} Å⁻¹\n\n"

                f"R² : {result['r2']:.6f}\n"

                f"Chi² : {result['chi2']:.2f}\n"

                f"Reduced Chi² : {result['reduced_chi2']:.2f}\n"

                f"Q min : {q_min}\n"

                f"Q max : {q_max}\n"

                f"SNIP Window : {window}\n"

                f"Smooth Scale : {smooth_scale:.0f}\n"

            )

            self.root.update()

            self.display_plots()

            for row in self.table.get_children():

                self.table.delete(row)

            for _, row in result[
                "peak_table"
            ].iterrows():

                self.table.insert(

                    "",

                    tk.END,

                    values=(

                        int(row["Peak"]),

                        f"{row['Q']:.4f}",

                        f"{row['d']:.3f}",

                        f"{row['Area_Percent']:.2f}"

                    )

                )

            if analysis_mode == (
                "Single Peak Analysis"
            ):

                row = result[
                    "peak_table"
                ].iloc[0]

                self.parameter_label.config(

                    text=

                    f"Peak Q : {result['main_peak_q']:.4f} Å⁻¹\n\n"

                    f"d-spacing : {result['main_peak_d']:.3f} Å\n\n"

                    f"FWHM : {result['main_peak_fwhm']:.4f} Å⁻¹\n\n"

                    f"Area : {result['main_peak_area']:.2f} %\n\n"

                    f"Eta : {result['main_peak_eta']:.4f}\n\n"

                    f"R² : {result['r2']:.6f}\n\n"

                    f"Chi² : {result['chi2']:.2f}\n\n"

                    f"Reduced Chi² : {result['reduced_chi2']:.2f}"

                )

            else:

                self.parameter_label.config(
                    text=""
                )   

            print()

            print(
                "Analysis Mode:",
                analysis_mode
            )

            print(
                "Peak Range:",
                peak_qmin,
                peak_qmax
            )

            print()    

        except Exception as e:

            traceback.print_exc()

            messagebox.showerror(
                "Analysis Error",
                str(e)
            )

        finally:

            self.run_button.config(
                state="normal"
            )

    def save_result(self):

        source_dir = os.path.join(
            BASE_DIR,
            "output",
            "_temp"
        )

        if not os.path.exists(
            source_dir
        ):

            messagebox.showerror(

                "Error",

                "Run analysis first"

            )

            return

        default_name = (
            os.path.splitext(
                os.path.basename(
                    self.filename
                )
            )[0]
        )

        save_window = tk.Toplevel(
            self.root
        )

        save_window.title(
            "Save Result"
        )

        save_window.geometry(
            "700x180"
        )

        save_window.transient(
            self.root
        )

        save_window.grab_set()

        save_window.resizable(
            False,
            False
        )

        tk.Label(

            save_window,

            text="Output Folder Name"

        ).pack(
            pady=10
        )

        entry = tk.Entry(

            save_window,

            width=100

        )

        entry.pack(
            padx=20,
            pady=5
        )

        entry.insert(
            0,
            default_name
        )

        entry.focus_set()
        
        def do_save():

            name = entry.get().strip()

            if not name:

                return

            source_dir = os.path.join(
                BASE_DIR,
                "output",
                "_temp"
            )

            if not os.path.exists(
                source_dir
            ):

                messagebox.showerror(

                    "Error",

                    "No analysis result found."

                )

                return

            target_dir = os.path.join(
                BASE_DIR,
                "output",
                name
            )

            if os.path.exists(
                target_dir
            ):

                answer = messagebox.askyesno(

                    "Overwrite?",

                    f"{name} already exists.\n"
                    "Overwrite?"

                )

                if not answer:

                    return

            import shutil

            shutil.copytree(

                source_dir,

                target_dir,

                dirs_exist_ok=True

            )

            answer = messagebox.askyesno(

                "Saved",

                f"Results saved in:\n{name}\n\n"
                "Open folder?"

            )

            if answer:

                os.startfile(
                    target_dir
                )

            save_window.destroy()

        tk.Button(

            save_window,

            text="Save",

            command=do_save,

            width=20

        ).pack(
            pady=20
        )

        save_window.bind(
            "<Return>",
            lambda event: do_save()
        )

    def save_batch_result(self):

        source_dir = os.path.join(

            BASE_DIR,

            "output",

            "_temp_batch"

        )

        if not os.path.exists(
            source_dir
        ):

            messagebox.showerror(

                "Error",

                "Run batch analysis first"

            )

            return

        from datetime import datetime

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M"
        )

        target_dir = os.path.join(

            BASE_DIR,

            "output",

            f"Batch_{timestamp}"

        )

        import shutil

        shutil.copytree(

            source_dir,

            target_dir,

            dirs_exist_ok=True

        )

        answer = messagebox.askyesno(

            "Saved",

            f"Batch results saved in:\n\n"
            f"{os.path.basename(target_dir)}\n\n"
            "Open folder?"

        )

        if answer:

            os.startfile(
                target_dir
            )
                  

    def open_output(self):

        output_path = os.path.join(
            BASE_DIR,
            "output"
        )

        try:

            if not os.path.exists(output_path):

                messagebox.showerror(
                    "Error",
                    f"Output folder not found:\n{output_path}"
                )

                return

            os.startfile(
                output_path
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def open_batch_summary(self):

        try:

            os.startfile(

                os.path.join(
                    BASE_DIR,
                    "output",
                    "_temp_batch",
                    "Batch_Summary.xlsx"
                )

            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )        

    def run_batch(self):

        scale_type = self.scale_var.get()

        background_method = (
            self.bg_method_var.get()
        )

        if self.foldername == "":

            messagebox.showerror(
                "Error",
                "Select a folder first"
            )

            return

        self.batch_button.config(
            state="disabled"
        )

        self.result_text.delete(
            "1.0",
            tk.END
        )

        self.result_text.insert(
            tk.END,
            "Running batch analysis...\n"
        )

        self.root.update()

        try:

            q_min = float(
                self.q_min_var.get()
            )

            q_max = float(
                self.q_max_var.get()
            )

            smooth_scale = float(
                self.smooth_var.get()
            )

            window = int(
                self.window_var.get()
            )

            arpls_lambda = float(
                self.lambda_var.get()
            )

            if not np.isfinite(arpls_lambda) or arpls_lambda <= 0:
                raise ValueError(
                    "arPLS Lambda must be a positive finite number."
                )

            summary_df = run_batch_analysis(

                self.foldername,

                q_min=q_min,

                q_max=q_max,

                window=window,

                smooth_scale=smooth_scale,

                scale_type=scale_type,

                background_method=background_method,

                arpls_lambda=arpls_lambda,

                log_callback=self.update_log

            )

            if len(summary_df) > 0:

                first_sample = summary_df.iloc[0][
                    "Sample"
                ]

                self.current_output_dir = os.path.join(
                    BASE_DIR,
                    "output",
                    "_temp_batch",
                    first_sample
                )

                self.display_plots()

                for row in self.batch_table.get_children():

                    self.batch_table.delete(row)

                for _, row in summary_df.iterrows():

                    self.batch_table.insert(

                        "",

                        tk.END,

                        values=(

                            row["Sample"],

                            f"{row['R2']:.3f}",

                            int(row["PeakCount"])

                        )

                    )

            self.result_text.insert(

                tk.END,

                "\n\n"
                "====================\n"
                "Batch Summary\n"
                "====================\n\n"

                f"Files Processed : {len(summary_df)}\n"

            )

        except Exception as e:

            messagebox.showerror(
                "Batch Error",
                str(e)
            )

        finally:

            self.batch_button.config(
                state="normal"
            )            

root = tk.Tk()

GIWAXSGUI(root)

root.mainloop()