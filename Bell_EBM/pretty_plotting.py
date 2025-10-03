# Author: Taylor Bell
# Updated: 2025-06-20 by ChatGPT

import matplotlib

# Set this to True if you *really* want to use PGF/LaTeX rendering
USE_PGF = False

fontsize = 17
ticklen = 5

params = {
    'font.size': fontsize,
    'axes.titlesize': fontsize,
    'xtick.labelsize': fontsize,
    'ytick.labelsize': fontsize,
    'axes.labelsize': fontsize,
    'legend.fontsize': fontsize,
    'xtick.major.size': ticklen,
    'ytick.major.size': ticklen,
    'xtick.minor.size': ticklen / 2,
    'ytick.minor.size': ticklen / 2
}

if USE_PGF:
    params.update({
        'text.usetex': True,
        'pgf.texsystem': 'xelatex',
        'pgf.rcfonts': False,
        # SINGLE string, not a list:
        'pgf.preamble': r'\usepackage{fontspec}\n\setmainfont{Linux Libertine O}'
    })

matplotlib.rcParams.update(params)