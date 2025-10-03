import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os


def combine_two_noise(curve0, curve1):

    df1 = pd.read_csv(curve0)
    df2 = pd.read_csv(curve1)

    phase1 = df1['orbital_phase']
    flux1  = np.random.normal(loc=df1['Fp/F*(ppm)'],
                              scale=df1['Fp/F*(ppm)']*0.1,
                              size=None)

    phase2 = df2['orbital_phase']
    flux2  = np.random.normal(loc=df2['Fp/F*(ppm)'],
                              scale=df2['Fp/F*(ppm)']*0.1,
                              size=None)

    plt.figure(figsize=(8,5))
    plt.plot(phase1, flux1, label='windspeed_0', color='tab:blue')
    plt.plot(phase2, flux2, label='windspeed_3000m/s', color='tab:orange')

    # Find maxima and add vertical lines
    max_phase1 = phase1.iloc[flux1.argmax()]
    max_phase2 = phase2.iloc[flux2.argmax()]

    for max_phase in [max_phase1, max_phase2]:
        plt.axvline(x=max_phase, color='red', linestyle='--', linewidth=1)
        plt.text(max_phase, plt.ylim()[1]*0.95, "max", color='red',
                 ha='center', va='bottom', fontsize=10)

    # Formatting
    plt.xlabel("Orbital Phase")
    plt.ylabel(r"$F_p / F_*$ (ppm)")
    plt.legend()
    plt.grid(False)  # remove grid

    base_filename = os.path.splitext(os.path.basename(curve0))[0]
    save_path = f"C:/irex/Bell_EBM/combine/{base_filename}_noise.pdf"
    plt.savefig(save_path, format='pdf')
    plt.close()


def combine_two(curve0, curve1):

    df1 = pd.read_csv(curve0)
    df2 = pd.read_csv(curve1)

    phase1 = df1['orbital_phase']
    flux1  = df1['Fp/F*(ppm)']

    phase2 = df2['orbital_phase']
    flux2  = df2['Fp/F*(ppm)']

    plt.figure(figsize=(8,5))
    plt.plot(phase1, flux1, label='windspeed_0', color='tab:blue')
    plt.plot(phase2, flux2, label='windspeed_3000m/s', color='tab:orange')

    # Find maxima and add vertical lines
    max_phase1 = phase1.iloc[flux1.argmax()]
    max_phase2 = phase2.iloc[flux2.argmax()]

    for max_phase in [max_phase1, max_phase2]:
        plt.axvline(x=max_phase, color='red', linestyle='--', linewidth=1)
        plt.text(max_phase, plt.ylim()[1]*0.95, "max", color='red',
                 ha='center', va='bottom', fontsize=10)

    # Formatting
    plt.xlabel("Orbital Phase")
    plt.ylabel(r"$F_p / F_*$ (ppm)")
    plt.legend()
    plt.grid(False)  # remove grid

    base_filename = os.path.splitext(os.path.basename(curve0))[0]
    save_path = f"C:/irex/Bell_EBM/combine/{base_filename}.pdf"
    plt.savefig(save_path, format='pdf')
    plt.close()


combine_two(
    r"C:\irex\Bell_EBM\plot_maker\K2-141 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\K2-141 b_windspeed3000_lightcurve.txt"
)

combine_two(
    r"C:\irex\Bell_EBM\plot_maker\K2-18 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\K2-18 b_windspeed3000_lightcurve.txt"
)

combine_two(
    r"C:\irex\Bell_EBM\plot_maker\KELT-9 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\KELT-9 b_windspeed3000_lightcurve.txt"
)

combine_two(
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 b_windspeed3000_lightcurve.txt"
)

combine_two(
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 e_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 e_windspeed3000_lightcurve.txt"
)

combine_two_noise(
    r"C:\irex\Bell_EBM\plot_maker\K2-141 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\K2-141 b_windspeed3000_lightcurve.txt"
)

combine_two_noise(
    r"C:\irex\Bell_EBM\plot_maker\K2-18 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\K2-18 b_windspeed3000_lightcurve.txt"
)

combine_two_noise(
    r"C:\irex\Bell_EBM\plot_maker\KELT-9 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\KELT-9 b_windspeed3000_lightcurve.txt"
)

combine_two_noise(
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 b_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 b_windspeed3000_lightcurve.txt"
)

combine_two_noise(
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 e_windspeed0_lightcurve.txt",
    r"C:\irex\Bell_EBM\plot_maker\TRAPPIST-1 e_windspeed3000_lightcurve.txt"
)