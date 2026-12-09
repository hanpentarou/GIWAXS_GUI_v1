
import numpy as np

from scipy import sparse
from scipy.sparse.linalg import spsolve


def arpls(
    y,
    lam=1e5,
    ratio=1e-6,
    max_iter=50
):

    L = len(y)

    D = sparse.diags(
        [1, -2, 1],
        [0, 1, 2],
        shape=(L - 2, L)
    )

    w = np.ones(L)

    for i in range(max_iter):
        W = sparse.spdiags(
            w,
            0,
            L,
            L
        )

        Z = W + lam * (
            D.transpose().dot(D)
        )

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

        wt = 1 / (
            1 + np.exp(
                2 * (
                    d - (
                        2 * s - m
                        )
                    ) 
                    / s
                )
            )

        if np.linalg.norm(
            w - wt
        ) / np.linalg.norm(w) < ratio:
            
            break

        w = wt

    return z
  

def subtract_background_arpls(
    q,
    raw,
    lam=1e3
):

    bg = arpls(
        raw,
        lam=lam
    )

    corrected = raw - bg

    corrected[
        corrected < 0
    ] = 0

    return bg, corrected
