
import pandas as pd
import numpy as np
import os
import glob

import traceback

from data_loader import load_giwaxs

from background import (
    subtract_background
)

from background_arpls import (
    subtract_background_arpls
)

from peak_detection import (
    detect_peaks_profile
)

from peak_fitting import (
    fit_peaks,
    fit_single_peak,
    pseudo_voigt,
    fwhm_pseudo_voigt,
    peak_area,
    calculate_r_squared,
    calculate_chi_square,
    calculate_reduced_chi_square
)

from export import (
    export_background_result,
    export_peak_fit,
    export_fit_curve_df,
    save_background_plots,
    export_peak_list,
    save_fit_plots,
    save_peak_components_plot,
    export_peak_components,
    export_peak_report,
    make_raw_background_df,
    make_fit_curve_df,
    make_peak_components_df,
    save_area_distribution_plot
)

from path_utils import BASE_DIR


def run_analysis(
        filename,
        q_min=0.18,
        q_max=None,
        window=40,
        smooth_scale=5e4,
        scale_type="Linear",
        background_method="SNIP + Spline",
        arpls_lambda=1e5,
        analysis_mode="Global Analysis",
        peak_qmin=None,
        peak_qmax=None,
        log_callback=None,
        output_dir=None
    ):

    if output_dir is None:

        output_dir = os.path.join(
            BASE_DIR,
            "output"
        )

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    def log(message):

        print(message)

        if log_callback:

            log_callback(message)

    print()
    print(f"Running analysis: {filename}")

    df = load_giwaxs(
        filename
    )

    df = df[
        df["Q"] >= q_min
    ].copy()

    if q_max is not None:

        df = df[
            df["Q"] <= q_max
        ].copy()

    q = df["Q"].values

    raw = df["Intensity"].values

    error = df["Error"].values

    if background_method == "arPLS":

        print(
            f"Using arPLS (Lambda={arpls_lambda:g})"
        )

        bg, corrected = (
            subtract_background_arpls(
                q,
                raw,
                lam=arpls_lambda
            )
        )

    else:

        print("Using SNIP")

        bg, corrected = (
            subtract_background(
                q,
                raw,
                window=window,
                smooth_scale=smooth_scale
            )
        )

    if analysis_mode == (
        "Single Peak Analysis"
    ):

        if peak_qmin is None or peak_qmax is None:
            raise ValueError(
                "Peak Q Min and Max must be specified."
            )

        if peak_qmin >= peak_qmax:
            raise ValueError(
                "Peak Q Min must be smaller than Peak Q Max."
            )

        mask = (
            (q >= peak_qmin)
            &
            (q <= peak_qmax)
        )

        q_fit = q[mask]
        corrected_fit = corrected[mask]
        error_fit = error[mask]


        if len(q_fit) < 6:
            raise ValueError(
                "Not enough data points in the selected peak range."
            )

        print()

        print(
            "Single Peak Mode"
        )

        print(
            "Number of points:",
            len(q_fit)
        )

        print()
      

    log(
        "Exporting ..."
    )

    export_background_result(
        q,
        raw,
        bg,
        corrected,
        output_dir
    )

    save_background_plots(
        q,
        raw,
        bg,
        corrected,
        output_dir,
        scale_type
    )

    log(
        "Detecting peaks ..."
    )

    if analysis_mode == (
        "Single Peak Analysis"
    ):

        peak_index = np.argmax(
            corrected_fit
        )

        peak_df = pd.DataFrame({

            "Q": [
                q_fit[peak_index]
            ],

            "Intensity": [
                corrected_fit[peak_index]
            ],

            "FWHM_pts": [
                20
            ]

        })

    else:
        peak_df = detect_peaks_profile(
            q,
            corrected
        )

    export_peak_list(
        peak_df,
        output_dir
    )

    log(
        "Pseudo-Voigt fitting ..."
    )

    if analysis_mode == (
        "Single Peak Analysis"
    ):

        popt, pcov, fit_curve, residual = (
            fit_single_peak(
                q_fit,
                corrected_fit,
                float(
                    peak_df.iloc[0]["Q"]
                ),
                error_fit
            )
        )

    else:
        popt, pcov, fit_curve, residual = (
            fit_peaks(
                q,
                corrected,
                peak_df,
                error
            )
        )

    if analysis_mode == (
        "Single Peak Analysis"
    ):
        fit_q = q_fit
        fit_corrected = corrected_fit
        fit_error = error_fit

    else:
        fit_q = q
        fit_corrected = corrected
        fit_error = error

    fit_results = []

    n = len(popt) // 4    

    for i in range(n):

        amp = popt[i * 4]

        center = popt[i * 4 + 1]

        sigma = popt[i * 4 + 2]

        eta = popt[i * 4 + 3]

        component = pseudo_voigt(
            fit_q,
            amp,
            center,
            sigma,
            eta
        )

        area_numerical = np.trapezoid(
            component,
            fit_q
        )

        fit_results.append({

        "Peak": i + 1,

        "Q": center,

        "d": 2 * np.pi / center,

        "FWHM": fwhm_pseudo_voigt(
            sigma,
            eta
        ),

        "Area_Analytical": peak_area(
            amp,
            sigma,
            eta
        ),

        "Area_Numerical": area_numerical,

        "Height": amp,

        "Eta": eta

})

    fit_df = pd.DataFrame(
    fit_results
)

    total_area = fit_df[
        "Area_Numerical"
    ].sum()

    fit_df[
        "Area_Percent"
    ] = (

        fit_df["Area_Numerical"]

        /

        total_area

        *

        100

    )

    r_squared = calculate_r_squared(
        fit_corrected,
        fit_curve
    )

    chi_square = calculate_chi_square(
        fit_corrected,
        fit_curve,
        fit_error
    )

    reduced_chi_square = (
        calculate_reduced_chi_square(
            fit_corrected,
            fit_curve,
            fit_error,
            len(popt)
        )
    )

    print()

    print(
        f"Global Fit R² = "
        f"{r_squared:.6f}"
    )

    print(
        f"Chi² = "
        f"{chi_square:.2f}"
    )

    print(
        f"Reduced Chi² = "
        f"{reduced_chi_square:.2f}"
    )

    export_peak_fit(
        fit_df,
        output_dir
    )

    raw_bg_df = make_raw_background_df(
        q,
        raw,
        bg,
        corrected
    )

    fit_curve_df = make_fit_curve_df(
        fit_q,
        fit_corrected,
        fit_curve,
        residual
    )

    component_df = make_peak_components_df(
        fit_q,
        fit_corrected,
        fit_curve,
        popt
    )

    export_peak_report(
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
    )

    export_fit_curve_df(
        fit_curve_df,
        output_dir
    )

    save_fit_plots(
        fit_q,
        fit_corrected,
        fit_curve,
        residual,
        output_dir,
        scale_type
    ) 

    save_peak_components_plot(
        fit_q,
        fit_corrected,
        popt,
        fit_curve,
        output_dir,
        scale_type
    )

    export_peak_components(
        component_df,
        output_dir
    )

    save_area_distribution_plot(
        fit_df,
        output_dir
    )

    print()
    print("Fit Results")
    print(fit_df)


    print()

    log(
        "Finished."
    )

    print(
        f"Results saved in {output_dir}"
    )

    print()

    main_peak = fit_df.loc[
        fit_df["Area_Percent"].idxmax()
    ]

    return {

        "r2": r_squared,

        "chi2": chi_square,

        "reduced_chi2": reduced_chi_square,

        "num_peaks": len(fit_df),

        "peak_table": fit_df[
            [
                "Peak",
                "Q",
                "d",
                "Area_Percent"
            ]
        ],

        "main_peak_q":
            float(main_peak["Q"]),

        "main_peak_d":
            float(main_peak["d"]),

        "main_peak_fwhm":
            float(main_peak["FWHM"]),

        "main_peak_area":
            float(main_peak["Area_Percent"]),

        "main_peak_eta":
            float(main_peak["Eta"])        

    }

def run_batch_analysis(
    folder,
    q_min=0.18,
    q_max=None,
    window=40,
    smooth_scale=5e4,
    scale_type="Linear",
    background_method="SNIP + Spline",
    arpls_lambda=1e5,
    log_callback=None
):

    from datetime import datetime

    batch_output_dir = os.path.join(
        BASE_DIR,
        "output",
        "_temp_batch"
    )

    import shutil

    if os.path.exists(
        batch_output_dir
    ):
        shutil.rmtree(
            batch_output_dir
        )

    os.makedirs(
        batch_output_dir,
        exist_ok=True
    )

    txt_files = glob.glob(
        os.path.join(
            folder,
            "*.txt"
        )
    )

    results = []

    total = len(txt_files)

    for i, filename in enumerate(txt_files):

        sample_name = os.path.splitext(
            os.path.basename(filename)
        )[0]

        output_dir = os.path.join(
            batch_output_dir,
            sample_name
        )

        if log_callback:

            log_callback(
                f"[{i+1}/{total}] {sample_name}"
            )

        result = run_analysis(
            filename,
            q_min=q_min,
            q_max=q_max,
            window=window,
            smooth_scale=smooth_scale,
            scale_type=scale_type,
            background_method=background_method,
            arpls_lambda=arpls_lambda,
            log_callback=log_callback,
            output_dir=output_dir
        )

        results.append({

            "Sample": sample_name,

            "R2": result["r2"],

            "Chi2": result["chi2"],

            "ReducedChi2": result["reduced_chi2"],

            "PeakCount": result["num_peaks"]

        })

    summary_df = pd.DataFrame(
        results
    )

    summary_df.to_excel(

        os.path.join(
            batch_output_dir,
            "Batch_Summary.xlsx"
        ),

        index=False

    )

    return summary_df