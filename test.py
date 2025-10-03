import csv
import os
import numpy as np
import matplotlib.pyplot as plt
import Bell_EBM as ebm
import astropy.constants as const  # for physical constants



def save_line_data(fig, filename_prefix):

    for ax_index, ax in enumerate(fig.axes):
        lines = ax.get_lines()
        for line_index, line in enumerate(lines):
            x = line.get_xdata()
            y = line.get_ydata()
            np.savez(f"{filename_prefix}_ax{ax_index}_line{line_index}.npz", x=x, y=y)
           

def save_image_data(fig, filename_prefix):
    for ax_index, ax in enumerate(fig.axes):
        images = ax.get_images()
        for img_index, im in enumerate(images):
            data = im.get_array()
            if hasattr(data, 'mask'):
                data = data.filled(np.nan)
            np.save(f"{filename_prefix}_ax{ax_index}_image{img_index}.npy", data)

DATA_COLUMN_pl_name=[] 
DATA_COLUMN_pl_rade: list[float] = [] 
DATA_COLUMN_pl_bmassj: list[float] = [] 
DATA_COLUMN_pl_orbper: list[float] = [] 
DATA_COLUMN_pl_orbsmax: list[float] = []
DATA_COLUMN_st_teff: list[float] = [] 
DATA_COLUMN_st_rad: list[float] = [] 
DATA_COLUMN_st_mass: list[float] = [] 
DATA_COLUMN_pl_inc: list[float] = [] 


output_dir = "output"
os.makedirs(output_dir, exist_ok=True)



def run_exoplanet_models(filename: str):
    # Clear previous contents
    DATA_COLUMN_pl_name.clear()
    DATA_COLUMN_pl_rade.clear()
    DATA_COLUMN_pl_bmassj.clear()
    DATA_COLUMN_pl_orbper.clear()
    DATA_COLUMN_pl_orbsmax.clear()
    DATA_COLUMN_st_teff.clear()
    DATA_COLUMN_st_rad.clear()
    DATA_COLUMN_st_mass.clear()
    DATA_COLUMN_pl_inc.clear()

    def safe_float(value):
        try:
            return float(value.strip())
        except:
            return None

    with open(filename, 'r', newline='') as csvfile:
        csv_file = csv.reader(csvfile)
        next(csv_file)  # Skip header

        for line_num, line in enumerate(csv_file, start=2):

        


            # Extract and convert
            name    = str(line[0])
            rade    = safe_float(line[5])
            bmassj  = safe_float(line[6])
            orbper  = safe_float(line[3])
            orbsmax = safe_float(line[4])
            inc     = safe_float(line[7])
            teff    = safe_float(line[9])
            rad     = safe_float(line[10])
            mass    = safe_float(line[11])

            # Skip rows with missing or non-numeric values
            if None in [name,rade, bmassj, orbper, orbsmax, inc, teff, rad, mass]:
                print(f"Line {line_num} skipped: missing data")
                continue

            # Append valid values
            DATA_COLUMN_pl_name.append(name)
            DATA_COLUMN_pl_rade.append(rade)
            DATA_COLUMN_pl_bmassj.append(bmassj)
            DATA_COLUMN_pl_orbper.append(orbper)
            DATA_COLUMN_pl_orbsmax.append(orbsmax)
            DATA_COLUMN_pl_inc.append(inc)
            DATA_COLUMN_st_teff.append(teff)
            DATA_COLUMN_st_rad.append(rad)
            DATA_COLUMN_st_mass.append(mass)

    #print(f"Parsed {len(DATA_COLUMN_pl_rade)} valid rows.")


           
           

run_exoplanet_models(r"C:\\irex\\Bell_EBM\\data.csv") 
#print(DATA_COLUMN_pl_bmassj)

for index in range (len(DATA_COLUMN_pl_rade)):
# Create planet object (convert units where needed)
        v= 3000  # m/s, example wind speed
        planet = ebm.Planet('bell2018',
                                rad=DATA_COLUMN_pl_rade[index] * const.R_earth.value,
                                mass=DATA_COLUMN_pl_bmassj[index] * const.M_jup.value,
                                Porb=DATA_COLUMN_pl_orbper[index],
                                a=DATA_COLUMN_pl_orbsmax[index]* const.au.value,
                                inc=DATA_COLUMN_pl_inc[index],
                                vWind=v)

                # Create star object
                
        star = ebm.Star(teff= DATA_COLUMN_st_teff[index], rad= DATA_COLUMN_st_rad[index], mass=DATA_COLUMN_st_mass[index])

                # Create system
        system = ebm.System(star, planet)



                # Run climate model
        Teq = system.get_teq()
        T0 = np.ones_like(system.planet.map.values) * Teq
        t0 = 0.
        t1 = t0 + system.planet.Porb * 2
        dt = system.planet.Porb / 10000.
        times, maps = system.run_model(T0, t0, t1, dt, verbose=False)




        output_data_dir = "C:/irex/Bell_EBM/wowitsdata"
        os.makedirs(output_data_dir, exist_ok=True)

        planet_name = DATA_COLUMN_pl_name[index]

        # Orbit plot + data
        fig = planet.orbit.plot_orbit()
        fig.savefig(f"C:/irex/Bell_EBM/pdf/{planet_name}_windspeed{v}_orbit.pdf", format='pdf')
        save_line_data(fig, os.path.join(output_data_dir, f"{planet_name}_orbit"))
        plt.close(fig)

        # Temperature map + data
        fig = system.planet.plot_map()
        fig.savefig(f"C:/irex/Bell_EBM/pdf/{planet_name}_windspeed{v}_tempmap.pdf", format='pdf')
        save_image_data(fig, os.path.join(output_data_dir, f"{planet_name}_tempmap"))
        plt.close(fig)

        # H2 dissociation map + data
        fig = system.planet.plot_H2_dissociation()
        fig.savefig(f"C:/irex/Bell_EBM/pdf/{planet_name}_windspeed{v}_H2diss.pdf", format='pdf')
        save_image_data(fig, os.path.join(output_data_dir, f"{planet_name}_H2diss"))
        plt.close(fig)

        # Lightcurve + data
        fig = system.plot_lightcurve()
        #orbphase = system.planet.Porb
        
        lcurve = system.lightcurve()
        lightcurve=[]
        y=0
        indent=1/len(lcurve)
        for x in lcurve:
            lightcurve.append(round(y, 3))
            y=y+indent
        pairs = list(zip(lcurve, lightcurve))

        
        
        filepath = f"C:/irex/Bell_EBM/lcurve_data/{planet_name}_windspeed{v}_lightcurve.txt"

        # Save as CSV
        with open(filepath, mode="w", newline="") as file:
            writer = csv.writer(file, delimiter=",")  # comma-separated
            writer.writerow(["Fp/F*(ppm)", "orbital_phase"])  # header
            writer.writerows(pairs)  # write all pairs

        fig.savefig(f"C:/irex/Bell_EBM/lcurve_graph/{planet_name}_lightcurve_windspeed{v}.pdf", format='pdf')
        save_line_data(fig, os.path.join(output_data_dir, f"{planet_name}_lightcurve"))
        plt.close(fig)

        # Temperature curve + data
        fig = system.plot_tempcurve()
        fig.savefig(f"C:/irex/Bell_EBM/pdf/{planet_name}_windspeed{v}_tempcurve.pdf", format='pdf')
        save_line_data(fig, os.path.join(output_data_dir, f"{planet_name}_tempcurve"))
        plt.close(fig)
          
        meanMap = np.mean(maps, axis=0)
        EPTD = np.max(meanMap) - np.min(meanMap)
        print(f" {planet_name} EPTD = {EPTD:.2f} K")