import numpy as np

from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.special import expit


def arpls(
    y,
    lam=1e5,
    ratio=1e-6,
    max_iter=50
):

    y = np.asarray(
        y,
        dtype=float
    )

    L = len(y)

    if L < 3:
        raise ValueError(
            "arPLS requires at least 3 data points."
        )

    D = sparse.diags(
        [1.0, -2.0, 1.0],
        [0, 1, 2],
        shape=(L - 2, L),
        format="csc",
        dtype=np.float64
    )

    H = lam * (D.T @ D)

    w = np.ones(L)

    for i in range(max_iter):

        W = sparse.diags(
            w,
            0,
            format="csc"
        )

        Z = (W + H).tocsc()

        z = spsolve(
            Z,
            w * y
        )

        d = y - z

        dn = d[d < 0]

        if len(dn) == 0:
            break

        m = np.mean(dn)
        s = np.std(dn)

        if not np.isfinite(s) or s <= 1e-12:
            break

        wt = expit(
            -2 * (
                d - (2 * s - m)
            ) / s
        )

        change = (
            np.linalg.norm(w - wt)
            /
            np.linalg.norm(w)
        )

        if change < ratio:
            break

        w = wt

    return z


def subtract_background_arpls(
    q,
    raw,
    lam=1e5
):

    bg = arpls(
        raw,
        lam=lam
    )

    corrected = raw - bg

    corrected = np.maximum(
        corrected,
        0
    )

    return bg, corrected