"""
export.py
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams["font.family"] = "Arial"
mpl.rcParams["axes.formatter.use_mathtext"] = True

from peak_fitting import pseudo_voigt


def set_plot_style(
    axis_type="Qz"
):

    if axis_type == "Qxy":

        xlabel = r"$Q_{xy}$ ($\mathrm{\AA}^{-1}$)"

    else:

        xlabel = r"$Q_{z}$ ($\mathrm{\AA}^{-1}$)"

    plt.xlabel(
        xlabel,
        fontsize=22,
        labelpad=20
    )

    plt.ylabel(
        "Intensity",
        fontsize=22,
        labelpad=20
    )

    plt.xticks(
        fontsize=16
    )

    plt.yticks(
        fontsize=16
    )

    plt.ticklabel_format(
        axis="y",
        style="scientific",
        scilimits=(0, 0)
    )

    ax = plt.gca()

    ax.spines["top"].set_linewidth(1.5)
    ax.spines["right"].set_linewidth(1.5)
    ax.spines["left"].set_linewidth(1.5)
    ax.spines["bottom"].set_linewidth(1.5)

    ax.tick_params(
        width=1.5,
        length=6
    )

    ax.yaxis.get_offset_text().set_size(
        16
    )


def export_background_result(
    q,
    raw,
    bg,
    corrected,
    output_dir
):

    import os

    pd.DataFrame({
        "Q": q,
        "Raw": raw
    }).to_excel(
        os.path.join(
            output_dir,
            "Raw_Data.xlsx"
        ),
        index=False
    )

    pd.DataFrame({
        "Q": q,
        "Background": bg
    }).to_excel(
        os.path.join(
            output_dir,
            "Background.xlsx"
        ),
        index=False
    )

    pd.DataFrame({
        "Q": q,
        "Corrected": corrected
    }).to_excel(
        os.path.join(
            output_dir,
            "Corrected.xlsx"
        ),
        index=False
    )


def export_peak_list(
    peak_df,
    output_dir
):

    import os

    peak_df.to_excel(
        os.path.join(
            output_dir,
            "Peak_List.xlsx"
        ),
        index=False
    )

def export_peak_fit(
    fit_df,
    output_dir
):

    import os

    fit_df.to_excel(
        os.path.join(
            output_dir,
            "Peak_Fit.xlsx"
        ),
        index=False
    )

def save_background_plots(
    q,
    raw,
    bg,
    corrected,
    output_dir,
    scale_type="Linear"
):
    
    import os

    plt.figure(figsize=(10, 6))

    plt.plot(
        q,
        raw,
        label="Raw Data"
    )

    plt.plot(
        q,
        bg,
        label="Background"
    )

    ax = plt.gca()

    ax.set_xlim(
        q.min(),
        q.max()
    )

    set_plot_style()

    plt.legend(
        fontsize=16
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            output_dir,
            "Raw_vs_BG.png"
        ),
        dpi=300
    )

    if scale_type == "Log":

        plt.yscale("log")

        plt.savefig(
            os.path.join(
                output_dir,
                "Raw_vs_BG_Log.png"
            ),
            dpi=300
        )

    plt.yscale("log")

    plt.savefig(
        os.path.join(
            output_dir,
            "Raw_vs_BG_Log.png"
        ),
        dpi=300
    )

    plt.close()

    plt.figure(figsize=(10, 6))

    plt.plot(
        q,
        corrected,
        label="Corrected"
    )

    ax = plt.gca()

    ax.set_xlim(
        q.min(),
        q.max()
    )

    set_plot_style()

    plt.legend(
        fontsize=16
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            output_dir,
            "Corrected.png"
        ),
        dpi=300
    )

    if scale_type == "Log":
        plt.yscale("log")
        plt.savefig(
            os.path.join(
                output_dir,
                "Corrected_Log.png"
            ),
            dpi=300
        )

    plt.yscale("log")

    plt.savefig(
        os.path.join(
            output_dir,
            "Corrected_Log.png"
        ),
        dpi=300
    )

    plt.close()

def save_fit_plots(
    q,
    corrected,
    fit_curve,
    residual,
    output_dir,
    scale_type="Linear"
):

    import os

    plt.figure(figsize=(10, 6))

    plt.plot(
        q,
        corrected,
        label="Corrected Data"
    )

    plt.plot(
        q,
        fit_curve,
        label="Pseudo-Voigt Fit"
    )

    ax = plt.gca()

    ax.set_xlim(
        q.min(),
        q.max()
    )

    plt.legend(
        fontsize=16
    )

    set_plot_style()

    plt.tight_layout()

    plt.savefig(

        os.path.join(
            output_dir,
            "Peak_Fit.png"
        ),
        dpi=300,
        bbox_inches="tight"
    )

    if scale_type == "Log":

        plt.yscale("log")

        plt.savefig(
            os.path.join(
                output_dir,
                "Peak_Fit_Log.png"
            ),
            dpi=300,
            bbox_inches="tight"
        )


    plt.close()

    plt.figure(figsize=(10, 4))

    plt.plot(
        q,
        residual
    )

    ax = plt.gca()

    ax.set_xlim(
        q.min(),
        q.max()
    )

    plt.axhline(
        0,
        linestyle="--"
    )

    plt.xlabel(
        r"$Q_{z}$ ($\mathrm{\AA}^{-1}$)",
        fontsize=18
    )

    plt.ylabel(
        "Residual",
        fontsize=18
    )

    plt.xticks(
        fontsize=16
    )

    plt.yticks(
        fontsize=16
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            output_dir,
            "Residual.png"
        ),
        dpi=300
    )

    plt.close()


def save_peak_components_plot(
    q,
    corrected,
    popt,
    fit_curve,
    output_dir,
    scale_type="Linear"
):

    import os

    plt.figure(figsize=(12, 7))

    plt.plot(
        q,
        corrected,
        color="black",
        label="Corrected Data"
    )

    plt.plot(
        q,
        fit_curve,
        color="red",
        linewidth=2,
        label="Total Fit"
    )

    n_peaks = len(popt) // 4

    colors = [
        "tab:blue",
        "tab:orange",
        "tab:green",
        "tab:red",
        "tab:purple",
        "tab:brown",
        "tab:pink"
    ]

    for i in range(n_peaks):

        amp = popt[i * 4]
        center = popt[i * 4 + 1]
        sigma = popt[i * 4 + 2]
        eta = popt[i * 4 + 3]

        component = pseudo_voigt(
            q,
            amp,
            center,
            sigma,
            eta
        )

        plt.plot(
            q,
            component,
            "--",
            color=colors[i % len(colors)],
            label=f"Peak {i+1}"
        )

    ax = plt.gca()

    ax.set_xlim(
        q.min(),
        q.max()
    )    

    set_plot_style()

    plt.legend(
        fontsize=16
    )

    plt.tight_layout()
    plt.savefig(
        os.path.join(
            output_dir,
            "Peak_Components.png"
        ),
        dpi=300,
        bbox_inches="tight"
    )

    if scale_type == "Log":
        plt.yscale("log")
        plt.savefig(
            os.path.join(
                output_dir,
                "Peak_Components_Log.png"
            ),
            dpi=300,
            bbox_inches="tight"
        )

    plt.yscale("log")

    plt.savefig(
        os.path.join(
            output_dir,
            "Peak_Components_Log.png"
        ),
        dpi=300
    )

    plt.close()

def export_peak_components(
    component_df,
    output_dir
):

    import os

    component_df.to_excel(
        os.path.join(
            output_dir,
            "Peak_Components.xlsx"
        ),
        index=False
    )

def export_peak_report(
        
    fit_df,

    component_df,

    fit_curve_df,

    raw_bg_df,

    r_squared,

    chi_square,

    reduced_chi_square,

    q_min,

    window,

    smooth_scale,

    background_method,

    output_dir

):

    import os

    with pd.ExcelWriter(
        os.path.join(
            output_dir,
            "Peak_Report.xlsx"
        )
    ) as writer:

        component_df.to_excel(
            writer,
            sheet_name="PeakComponents",
            index=False
        )

        fit_curve_df.to_excel(
            writer,
            sheet_name="Residuals",
            index=False
        )

        raw_bg_df.to_excel(
            writer,
            sheet_name="RawBackground",
            index=False
        )

        summary_df = pd.DataFrame({

            "Metric": [

                "Background_Method",

                "q_min",

                "window",

                "smooth_scale",

                "Peak_Count",

                "R2",

                "ChiSquare",

                "ReducedChiSquare"


            ],

            "Value": [

                background_method,

                q_min,

                window,

                smooth_scale,

                len(fit_df),

                r_squared,

                chi_square,

                reduced_chi_square      

            ]

        })

        summary_df.to_excel(

            writer,

            sheet_name="Summary",

            index=False

        )

        fit_df.to_excel(

            writer,

            sheet_name="PeakParameters",

            index=False

        )

def make_raw_background_df(
    q,
    raw,
    bg,
      corrected
):

    return pd.DataFrame({

        "Q": q,

        "Raw": raw,

        "Background": bg,

        "Corrected": corrected

    })

def make_fit_curve_df(
    q,
    corrected,
    fit_curve,
    residual
):

    return pd.DataFrame({

        "Q": q,

        "Corrected": corrected,

        "Fit": fit_curve,

        "Residual": residual

    })

def make_peak_components_df(
    q,
    corrected,
    fit_curve,
    popt
):

    component_df = pd.DataFrame()

    component_df["Q"] = q
    component_df["Corrected"] = corrected
    component_df["TotalFit"] = fit_curve

    n_peaks = len(popt) // 4

    for i in range(n_peaks):

        amp = popt[i * 4]
        center = popt[i * 4 + 1]
        sigma = popt[i * 4 + 2]
        eta = popt[i * 4 + 3]

        component = pseudo_voigt(
            q,
            amp,
            center,
            sigma,
            eta
        )

        component_df[
            f"Peak_{i+1}"
        ] = component

    return component_df

def export_fit_curve_df(
    fit_curve_df,
    output_dir
):

    import os

    fit_curve_df.to_excel(
        os.path.join(
            output_dir,
            "Fit_Curve_Residual.xlsx"
        ),
        index=False
    )

def save_area_distribution_plot(
    fit_df,
    output_dir
):

    import os

    plt.figure(
        figsize=(8, 6)
    )

    plt.bar(
        fit_df["Peak"],
        fit_df["Area_Percent"],
        color="tab:blue"
    )

    plt.xlabel(
        "Peak Number",
        fontsize=18
    )

    plt.ylabel(
        "Area Percent (%)",
        fontsize=18
    )

    plt.xticks(
    fontsize=16
    )

    plt.yticks(
        fontsize=16
    )

    plt.title(
        "Peak Area Distribution",
        fontsize=18
    )

    plt.tight_layout()

    plt.savefig(
        os.path.join(
            output_dir,
            "Area_Distribution.png"
        ),
        dpi=300
    )

    plt.close()   